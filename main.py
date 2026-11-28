from fastapi import FastAPI
from pydantic import BaseModel
import html

app = FastAPI(title="FastAPI Guard", version="1.0.0")

class TextPayload(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/api/sanitize")
def sanitize(payload: TextPayload):
    safe_text = html.escape(payload.text)
    return {"sanitized": safe_text}
