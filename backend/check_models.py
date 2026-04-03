import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

try:
    client = genai.Client()
    print("Available Models supporting generateContent:")
    for model in client.models.list():
        print(f"- {model.name}")
except Exception as e:
    print(f"Error listing models: {e}")
