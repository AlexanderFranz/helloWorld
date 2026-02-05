from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.ai import generate_reply

app = FastAPI(title="HelloWorld AI Studio", version="0.1.0")


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/", response_class=HTMLResponse)
def read_index() -> HTMLResponse:
    with open("app/static/index.html", "r", encoding="utf-8") as file:
        return HTMLResponse(content=file.read())


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/api/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    reply = generate_reply(payload.message)
    return ChatResponse(reply=reply)
