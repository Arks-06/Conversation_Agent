import base64
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from pydantic import ValidationError

from app.schemas import ClientPayload, ServerPayload
from app.stt import process_audio_chunk
from app.agent import generate_text_stream
from app.tts import generate_audio_stream
import uuid

router = APIRouter()

@router.websocket("/ws/chat")
async def websocket_chat_endpoint(websocket: WebSocket):
    """
    Main WebSocket lifecycle handler. Manages the persistent connection,
    accumulates voice data state, and orchestrates the audio pipeline execution.
    """
    await websocket.accept()
    current_session_id = str(uuid.uuid4())

    audio_buffer = bytearray() # This buffer lives in RAM for the duration of this connection.

    try:
        while True:
            json_data = await websocket.receive_json() 
            # receive JSON data from the frontend

            try: # validating the incoming json against the inbound schema
                payload = ClientPayload(**json_data)
            except ValidationError as e:
                # if the frontend throws a tantrum or sends malformed JSON, we log it but keep the websocket alive instead of crashing it
                print(f"Malformed payload received: {e}")
                continue

            if payload.event == "audio_chunk":
                if payload.data:
                    chunk_bytes = base64.b64decode(payload.data)
                    # decode the Base64 chunk string into raw bytes
                    audio_buffer.extend(chunk_bytes)
                    # append it directly to the live, volatile audio buffer state

            elif payload.event == "stop_speaking":
                # gate keeper: User is done talking, execute pipeline
                if len(audio_buffer) == 0:
                    continue

                print("User stopped speaking. Processing pipeline...")

                compiled_base64_audio = base64.b64encode(audio_buffer).decode("utf-8")
                # re-encode the entire accumulated buffer to Base64 for stt.py

                # Speech-to-Text execution
                stt_output = process_audio_chunk(compiled_base64_audio)
                print(f"Transcript: {stt_output.transcript}")

                if stt_output.transcript.strip():
                    text_token_stream = generate_text_stream(
                        user_text=stt_output.transcript, 
                        session_id=current_session_id
                    )
                    # transcript to Agent -> gets text token stream generator
                    audio_out_stream = generate_audio_stream(text_token_stream)
                    # text token stream to TTS -> gets base64 audio stream generator
                    
                    # loop over outbound audio chunks and stream them immediately to frontend
                    for b64_audio_chunk in audio_out_stream:
                        server_response = ServerPayload(
                            event="audio_chunk",
                            data=b64_audio_chunk
                        )
                        await websocket.send_json(server_response.model_dump())

                # signal to the frontend that the bot has finished its turn
                finish_notification = ServerPayload(event="bot_finished")
                await websocket.send_json(finish_notification.model_dump())

                # clear the buffer entirely so the next utterance starts fresh
                audio_buffer.clear()
                print("Pipeline complete. State reset for next turn.")

    except WebSocketDisconnect:
        print("Client disconnected normally.")
    except Exception as e:
        print(f"Catastrophic pipeline error: {e}")
    finally:
        # Final safety cleanup when connection terminates
        audio_buffer.clear()