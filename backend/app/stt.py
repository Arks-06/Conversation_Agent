import base64 
from groq import Groq
from app.config import GROQ_API_KEY, STT_MODEL
from app.schemas import STTOutput

client = Groq(api_key=GROQ_API_KEY)

def process_audio_chunk(base64_audio: str) -> STTOutput:
    """
    Decodes a base64 audio string into raw bytes in RAM, sends it 
    to Groq's Whisper API, and returns the transcribed text.
    """

    audio_bytes = base64.b64decode(base64_audio)

    transcription = client.audio.transcriptions.create(
        file=("chunk.wav", audio_bytes),
        model=STT_MODEL,
        response_format="json",  # a JSON object with a .text attribute
        language="en"            # hardcoding English slightly improves processing speed
    )

    return STTOutput(transcript=transcription.text)