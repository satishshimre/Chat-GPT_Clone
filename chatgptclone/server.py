# server.py
import os, openai, asyncio
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse, FileResponse, PlainTextResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()
openai.api_key = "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"


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return FileResponse("index.html")

@app.post("/chat")
async def chat(request: Request):
    try:
        body = await request.json()
        messages = body.get("messages", [])
        resp = await openai.ChatCompletion.acreate(
            model="gpt-4.1",
            messages=messages,
            stream=True,
        )

        async def stream():
            async for chunk in resp:
                if chunk.choices[0].delta.get("content"):
                    yield chunk.choices[0].delta.content
        return StreamingResponse(stream(), media_type="text/plain")

    except Exception as e:
        # Log the error for you
        print("OPENAI ERROR:", e)
        # Send a readable message to the front‑end
        return PlainTextResponse(f"Error: {e}", status_code=500)



