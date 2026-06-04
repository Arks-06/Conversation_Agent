import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

# Initialize client using your existing API key
client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))

print("Fetching allowed voices for your account...\n")
response = client.voices.get_all()

for v in response.voices:
    print(f"Name: {v.name}  |  ID: {v.voice_id}")