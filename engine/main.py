from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="ESC Engine")


class Message(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(message: Message):
    return {"reply": f"You said: {message.text}"}
    
