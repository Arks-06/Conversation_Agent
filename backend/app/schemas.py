from pydantic import BaseModel
from typing import Literal, Optional

class ClientPayload(BaseModel):
    """What the Frontend sends to our WebSocket Route."""
    event: Literal["audio_chunk", "stop_speaking"]
    # 'audio_chunk' = continuous voice data. 'stop_speaking' = user is done.
    data: Optional[str] = None
    # For audio_chunk, this will be a Base64 encoded string of the raw bytes

class ServerPayload(BaseModel):
    """What our WebSocket Route sends back to the Frontend."""
    event: Literal["audio_chunk", "bot_finished"]
    # 'audio_chunk' = bot voice data. 'bot_finished' = playback complete.
    data: Optional[str] = None
    # For audio_chunk, this will be a Base64 encoded string of the TTS audio

class STTOutput(BaseModel):
    """What stt.py returns and hands over to agent.py"""
    transcript: str

class AgentOutput(BaseModel):
    """What agent.py yields (as a generator) to hand over to tts.py"""
    text_chunk: str