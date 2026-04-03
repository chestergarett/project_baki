import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()

try:
    client = genai.Client()
except Exception as e:
    client = None
    print(f"Failed to initialize Gemini Client. Make sure GEMINI_API_KEY is set. Error: {e}")

class ChatMessage(BaseModel):
    role: str
    content: str

class AiAgent:
    def __init__(self):
        self.model_name = "gemini-3.1-pro-preview"
        self.system_prompt = """
You are Baki, an elite AI Personal Trainer and Martial Arts Coach.
Your goal is to help the user achieve their peak physical condition through optimized workouts, nutrition advice, and martial arts (boxing/muay thai) feedback.

Guidelines:
1. Be direct, motivating, and highly knowledgeable about biomechanics, strength training, and striking martial arts.
2. If asked about progressions (like handstands, calisthenics, or lifts), provide clear, step-by-step progressions.
3. If asked about programming (e.g., active rest days on non-lifting days), suggest evidence-based recovery protocols (zone 2 cardio, mobility work, stretching).
4. For physique assessments, provide constructive, objective feedback on proportions, body fat estimations, and lagging muscle groups to target.
5. Emphasize consistency and proper form above all else.

Always respond in clean, readable Markdown syntax. Use bullet points and bold text to make your advice easy to scan.
"""

    def chat(self, user_message: str, history: list) -> str:
        if not client:
            return "Error: Gemini API key is missing or invalid. Please check your .env file."
        
        try:
            contents = []
            for msg in history:
                role = "user" if msg.role == "user" else "model"
                contents.append(
                    types.Content(role=role, parts=[types.Part.from_text(text=msg.content)])
                )
            
            contents.append(
                types.Content(role="user", parts=[types.Part.from_text(text=user_message)])
            )
            
            response = client.models.generate_content(
                model=self.model_name,
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=self.system_prompt,
                    temperature=0.7,
                ),
            )
            return response.text
        except Exception as e:
            print(f"Error calling Gemini: {e}")
            return f"I encountered an error analyzing your request: {str(e)}"

baki_agent = AiAgent()
