import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

STT_MODEL = "whisper-large-v3-turbo"      
AGENT_MODEL = "llama-3.3-70b-versatile"   
TTS_VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5433/ai_bot")