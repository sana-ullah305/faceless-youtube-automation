#!/usr/bin/env python3
"""
OpenAI-compatible API server wrapping g4f for browser-use Agent.
"""
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import asyncio
import g4f

app = FastAPI()

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatCompletionRequest(BaseModel):
    model: str = "auto"
    messages: List[ChatMessage]
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = None
    stream: Optional[bool] = False

@app.post("/v1/chat/completions")
async def chat_completions(req: ChatCompletionRequest):
    try:
        response = g4f.ChatCompletion.create(
            model=req.model,
            messages=[{"role": m.role, "content": m.content} for m in req.messages],
        )
        return JSONResponse(content={
            "id": "chatcmpl-g4f",
            "object": "chat.completion",
            "model": req.model or "auto",
            "choices": [{
                "index": 0,
                "message": {"role": "assistant", "content": response},
                "finish_reason": "stop"
            }],
            "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
        })
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)

@app.get("/v1/models")
async def models():
    return JSONResponse(content={"data": [{"id": "auto", "object": "model"}]})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=1337)
