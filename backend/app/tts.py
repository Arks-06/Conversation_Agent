import base64
from typing import Iterator
from elevenlabs.client import ElevenLabs

from app.config import ELEVENLABS_API_KEY, TTS_VOICE_ID #ELEVENLABS_MODEL_ID

# object-oriented client
client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

def generate_audio_stream(text_iterator: Iterator[str]) -> Iterator[str]:
    """
    Consumes the live text generator, chunks it into sentences, 
    and sends complete audio files per sentence to the browser.
    """
    sentence_buffer = ""
    terminators = {".", "?", "!", "\n"}
    
    for token in text_iterator:
        sentence_buffer += token
        
        if any(term in token for term in terminators):
            text_to_synth = sentence_buffer.strip()
            if text_to_synth:
                # audio stream for this specific sentence
                audio_stream = client.text_to_speech.stream(
                    text=text_to_synth, 
                    voice_id=TTS_VOICE_ID,
                )
                
                # tiny fragments into one complete MP3 file for the browser
                sentence_audio_bytes = b"".join([chunk for chunk in audio_stream if isinstance(chunk, bytes)])
                
                # Send the fully playable sentence to the frontend
                yield base64.b64encode(sentence_audio_bytes).decode("utf-8")
                        
            sentence_buffer = ""
            
    final_text = sentence_buffer.strip()
    if final_text:
        audio_stream = client.text_to_speech.stream(
            text=final_text, 
            voice_id=TTS_VOICE_ID,
        )
        final_audio_bytes = b"".join([chunk for chunk in audio_stream if isinstance(chunk, bytes)])
        yield base64.b64encode(final_audio_bytes).decode("utf-8")