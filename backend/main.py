from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv

from ai_agent import baki_agent, ChatMessage as AgentChatMessage

load_dotenv()

app = FastAPI(title="Project Baki API", version="0.1.0")

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, change to frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    user_id: str
    message: str
    history: list[ChatMessage] = []

class ChatResponse(BaseModel):
    response: str
    
@app.get("/")
def read_root():
    return {"message": "Project Baki API is running"}

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    print(f"Received message: {request.message}")
    
    # Send history and current message to the AI agent
    try:
        ai_response = baki_agent.chat(user_message=request.message, history=request.history)
    except Exception as e:
        print(f"Error: {e}")
        ai_response = "I encountered an error connecting to my core processing unit."
        
    return {"response": ai_response}
