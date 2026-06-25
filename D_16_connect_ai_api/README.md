# D_16 — Gemini Chat API (FastAPI + LangChain)

A FastAPI backend that powers the **chat-ui** Next.js frontend. It connects to **Google Gemini** through **LangChain**, keeps conversation memory per session, and exposes a small REST API for chat, history, and session management.

This module is the capstone of the AI/API track in **FirstPythonProject** — it combines ideas from earlier lessons into one full-stack chat app.

---

## What This Module Adds

Building on earlier projects, `D_16_connect_ai_api` brings together:

| Earlier module | What you learned | How it is used here |
|---|---|---|
| `D_7_Gemini_api` | Calling Gemini with the Google GenAI SDK | Same model (`gemini-2.5-flash`), now via LangChain's Gemini integration |
| `D_9_Chat_bot_gemini` | Multi-turn chat with conversation context | Replaced with LangChain `InMemoryChatMessageHistory` per session |
| `D_13_langchain` | Prompts, LCEL chains (`prompt \| llm`) | `ChatPromptTemplate` + `MessagesPlaceholder` + `ChatGoogleGenerativeAI` |
| `D_15_backend` | Basic FastAPI endpoints | Expanded into a real chat API with CORS, validation, and multiple routes |
| `D_3_venv_pipe_api` | Virtual envs and API dependencies | Same pattern: `requirements.txt` + `uvicorn` |

**New in D_16:**
- LangChain-powered chat chain with system prompt and message history
- Session-based memory (`session_id` → `InMemoryChatMessageHistory`)
- CORS enabled for the Next.js frontend (`localhost:3000`)
- Endpoints to send messages, fetch history, clear sessions, and health-check
- Paired with the **chat-ui** frontend (markdown rendering, history sidebar, localStorage persistence)

---

## Features

### Backend (this project)

- **Gemini 2.5 Flash** via `langchain-google-genai`
- **Conversation memory** — each `session_id` keeps its own chat history in memory
- **LangChain LCEL chain** — `ChatPromptTemplate | ChatGoogleGenerativeAI`
- **System prompt** — assistant is instructed to be helpful and use markdown when useful
- **REST API** — simple JSON request/response for the frontend
- **CORS** — allows requests from the local Next.js app
- **Session management** — clear a session or retrieve its message history

### Frontend (chat-ui — separate repo)

The frontend lives at `WebstormProjects/chat-ui` and connects to this API:

- Polished chat UI with indigo theme and animations
- **Markdown rendering** for AI replies (code blocks, lists, tables, links)
- **Copy button** on code blocks
- **History sidebar** — browse, switch, and delete past conversations
- **localStorage persistence** — chats survive page refresh
- **New chat** — starts a fresh session with a new `session_id`
- Syncs with backend history via `GET /chat/history/{session_id}` when needed

---

## API Endpoints

| Method | Path | Description |
|---|---|---|
| `POST` | `/chat` | Send a message and get an AI reply |
| `POST` | `/chat/clear` | Delete server-side history for a session |
| `GET` | `/chat/history/{session_id}` | Get all messages for a session |
| `GET` | `/health` | Health check |

### `POST /chat`

**Request body:**
```json
{
  "message": "Hello, what is Python?",
  "session_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

**Response:**
```json
{
  "response": "Python is a high-level programming language..."
}
```

### `POST /chat/clear`

**Request body:**
```json
{
  "session_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

**Response:**
```json
{
  "status": "cleared"
}
```

### `GET /chat/history/{session_id}`

**Response:**
```json
{
  "messages": [
    { "role": "user", "content": "Hello" },
    { "role": "assistant", "content": "Hi! How can I help?" }
  ]
}
```

---

## Project Structure

```
D_16_connect_ai_api/
├── main.py              # FastAPI app, LangChain chain, session store
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

---

## Setup

### 1. Environment variables

Create a `.env` file in this folder (or use the one from your project root):

```env
GEMINI_API_KEY=your_api_key_here
```

### 2. Install dependencies

```bash
cd D_16_connect_ai_api
pip install -r requirements.txt
```

### 3. Run the server

```bash
uvicorn main:app --reload
```

The API runs at **http://127.0.0.1:8000**.

Interactive docs: **http://127.0.0.1:8000/docs**

### 4. Run the frontend

In a separate terminal:

```bash
cd path/to/chat-ui
npm install
npm run dev
```

Open **http://localhost:3000** — the UI sends requests to `http://127.0.0.1:8000`.

---

## How LangChain Memory Works Here

1. The frontend sends a `session_id` with every message (one ID per conversation).
2. The backend looks up or creates an `InMemoryChatMessageHistory` for that ID.
3. Before calling Gemini, the chain receives prior messages through `MessagesPlaceholder(variable_name="history")`.
4. After the reply, the user message and AI response are saved to that session's history.
5. Follow-up messages in the same session include full context automatically.

```python
# Simplified flow
history = get_session_history(session_id)
response = chain.invoke({
    "input": user_message,
    "history": history.messages,
})
history.add_user_message(user_message)
history.add_ai_message(response.content)
```

> **Note:** History is stored in memory. It is lost when the server restarts. The frontend also saves conversations in `localStorage`, so the UI history survives refreshes even if the backend memory is cleared.

---

## FirstPythonProject — Full Learning Path

Overview of modules in this repo and how they connect:

| Module | Topic |
|---|---|
| `D_1_variable_loop_fun` | Python basics — variables, loops, functions |
| `D_2_list_dict_file_cli` | Lists, dicts, files, CLI |
| `D_3_venv_pipe_api` | Virtual environments and pip |
| `D_4_ML_basics_(supervised, overfitting)` | ML fundamentals |
| `D_5_scikit_learn_simple_model` | Scikit-learn — regression and classification |
| `D_6_LLM_basics` | LLM concepts |
| `D_7_Gemini_api` | First Gemini API calls |
| `D_8_text_summarizer_using_gemini` | Text summarization with Gemini |
| `D_9_Chat_bot_gemini` | CLI chatbot with Gemini interactions API |
| `D_11_embeddings` | Embeddings |
| `D_12_semantic_search` | Semantic search |
| `D_13_langchain` | LangChain prompts and LCEL chains |
| `D_15_backend` | Intro to FastAPI |
| **`D_16_connect_ai_api`** | **Full chat API + LangChain memory (this module)** |

---

## Tech Stack

- **FastAPI** — web framework and API
- **Uvicorn** — ASGI server
- **LangChain** — prompt templates, chains, chat history
- **langchain-google-genai** — Gemini integration
- **python-dotenv** — load `GEMINI_API_KEY` from `.env`
- **Pydantic** — request/response validation

---

## Possible Next Steps

- Persist sessions to a database (SQLite, Redis) instead of in-memory storage
- Add streaming responses (`StreamingResponse`) for token-by-token replies
- Add authentication and rate limiting
- Deploy backend (Railway, Render, Fly.io) and frontend (Vercel)
