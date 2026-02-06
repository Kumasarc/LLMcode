from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict
from llm_backend import chat_with_llama

app = FastAPI(title="Customer Self-Service API Gateway")

# Request schema
class ChatRequest(BaseModel):
    customer_id: str
    messages: List[Dict[str, str]]

# Response schema
class ChatResponse(BaseModel):
    reply: str

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    try:
        reply = chat_with_llama(request.messages)
        return ChatResponse(reply=reply)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
