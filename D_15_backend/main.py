from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ChatResponse(BaseModel):
    message:str

@app.post("/chat")
def chat(data: ChatResponse):
    return {"response": data.message}
