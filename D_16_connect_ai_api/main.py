from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=API_KEY,
    temperature=0.7,
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful, friendly AI assistant. Be clear and concise. "
        "Use markdown formatting when it helps readability.",
    ),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}"),
])

chain = prompt | llm

session_store: dict[str, InMemoryChatMessageHistory] = {}


def get_session_history(session_id: str) -> InMemoryChatMessageHistory:
    if session_id not in session_store:
        session_store[session_id] = InMemoryChatMessageHistory()
    return session_store[session_id]


app = FastAPI(title="Gemini Chat API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    session_id: str = Field(default="default")


class ClearRequest(BaseModel):
    session_id: str


@app.post("/chat")
async def chat(data: ChatRequest):
    history = get_session_history(data.session_id)
    response = chain.invoke({
        "input": data.message,
        "history": history.messages,
    })
    history.add_user_message(data.message)
    history.add_ai_message(response.content)
    return {"response": response.content}


@app.post("/chat/clear")
async def clear_chat(data: ClearRequest):
    session_store.pop(data.session_id, None)
    return {"status": "cleared"}


@app.get("/chat/history/{session_id}")
async def get_history(session_id: str):
    history = session_store.get(session_id)
    if not history:
        return {"messages": []}

    messages = []
    for msg in history.messages:
        role = "user" if msg.type == "human" else "assistant"
        messages.append({"role": role, "content": msg.content})
    return {"messages": messages}


@app.get("/health")
async def health():
    return {"status": "ok"}
