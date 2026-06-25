# FirstPythonProject

This is my **personal self-learning repo** — the way I teach myself Python and AI by building small projects, one module at a time. It moves from **language basics** → **machine learning** → **LLMs and Gemini** → **APIs and full-stack chat**. Each folder is a lesson I worked through on my own (`D_*` = day/module).

---

## Overview

I use this project to learn by doing. Instead of only reading tutorials, I write code, break things, fix them, and stack new skills on top of older ones — from variables and loops to a Gemini-powered chat API with LangChain memory. The modules are ordered so each step builds on the last.

**Main themes:**
- Python fundamentals (data structures, files, CLI)
- Virtual environments and external APIs
- ML theory and scikit-learn models
- LLM concepts and Google Gemini
- Embeddings and semantic search
- LangChain chains and conversation memory
- FastAPI backends connected to a Next.js chat UI

---

## Project Structure

```
FirstPythonProject/
├── D_1_variable_loop_fun/          # Variables, functions, loops
├── D_2_list_dict_file_cli/         # Lists, dicts, files, CLI menus
├── D_3_venv_pipe_api/              # venv, pip, HTTP requests
├── D_4_ML_basics_(supervised, overfitting)/
├── D_5_scikit_learn_simple_model/  # Regression & classification
├── D_6_LLM_basics/                 # LLM concepts (notes)
├── D_7_Gemini_api/                 # First Gemini API calls
├── D_8_text_summarizer_using_gemini/
├── D_9_Chat_bot_gemini/            # CLI chatbot with memory
├── D_11_embeddings/                # Text embeddings
├── D_12_semantic_search/           # Cosine similarity search
├── D_13_langchain/                 # LangChain prompts & LCEL
├── D_15_backend/                   # Intro FastAPI
├── D_16_connect_ai_api/            # Full chat API + LangChain
└── First_Summary_Test/             # Capstone-style inventory CLI
```

> **Note:** There is no `D_10` or `D_14` folder in this repo.

---

## Modules

### Phase 1 — Python Foundations

| Module | What it covers | Key files |
|---|---|---|
| **D_1** | Variables, functions, `for`/`while` loops | `variable_loop_functions.py` |
| **D_2** | Lists, dictionaries, reading/writing files, interactive CLI | `list_dict_file_cli.py`, `data.txt`, `note.txt` |
| **D_3** | Calling a public REST API with `requests` | `main.py`, `requirements.txt` |
| **First_Summary_Test** | Combined exercise: inventory CLI, live USD→ETB rates, file reports | `test.py`, `excersice.md` |

**D_1** — Practice with variables, user profiles, looping over ranges and lists, and a countdown `while` loop.

**D_2** — Work with lists and dicts, read/write/append files, and build a simple note-taking CLI menu.

**D_3** — Fetch random advice from `api.adviceslip.com` using `requests`, with basic error handling.

**First_Summary_Test** — A small inventory manager: list of product dicts, exchange-rate API, total value in ETB, and report export to `inventory_report.txt`.

---

### Phase 2 — Machine Learning

| Module | What it covers | Key files |
|---|---|---|
| **D_4** | Supervised learning, overfitting, underfitting, prevention techniques | `ml_basics.md` |
| **D_5** | scikit-learn models with NumPy | `linear_regression.py`, `classification.py`, notes |

**D_4** — Written notes on classification vs regression, the bias–variance tradeoff, and methods like cross-validation and regularization.

**D_5** — Two practical examples:
- **Linear regression** — predict revenue from items sold
- **Decision tree classifier** — predict restock urgency from stock level and sales velocity

---

### Phase 3 — LLMs & Gemini

| Module | What it covers | Key files |
|---|---|---|
| **D_6** | Tokens, context window, temperature, prompt engineering | `Note.md` |
| **D_7** | Basic Gemini chat loop in the terminal | `main.py` |
| **D_8** | Text summarization with system instructions | `main.py` |
| **D_9** | Multi-turn CLI chatbot using Gemini interactions API | `main.py` |

**D_6** — Conceptual foundation: how LLMs predict tokens, what context windows and temperature mean, and why hallucinations matter.

**D_7** — Simple `while True` loop calling `gemini-2.5-flash` via the Google GenAI SDK.

**D_8** — Summarize user input with a system prompt, configurable detail level, and low temperature for factual output.

**D_9** — Stateful terminal chatbot using `previous_interaction_id` so Gemini remembers the conversation.

---

### Phase 4 — Embeddings & Search

| Module | What it covers | Key files |
|---|---|---|
| **D_11** | Generating embedding vectors with Gemini | `main.py` |
| **D_12** | Semantic search with cosine similarity | `main.py` |

**D_11** — Embed a sentence with `gemini-embedding-001` and inspect the numeric vector.

**D_12** — Embed multiple documents and a query, then find the best match using `sklearn.metrics.pairwise.cosine_similarity`.

---

### Phase 5 — LangChain, APIs & Full-Stack Chat

| Module | What it covers | Key files |
|---|---|---|
| **D_13** | LangChain `PromptTemplate`, LCEL (`prompt \| llm`), Gemini integration | `main.py`, `Note.md` |
| **D_15** | Minimal FastAPI POST endpoint | `main.py` |
| **D_16** | Production-style chat API with session memory and CORS | `main.py`, `requirements.txt` |

**D_13** — First LangChain chain: format a prompt for an Ethiopian shop assistant and pipe it into `ChatGoogleGenerativeAI`.

**D_15** — Hello-world FastAPI server that echoes a chat message back.

**D_16** — Capstone backend:
- FastAPI + CORS for a Next.js frontend
- LangChain `ChatPromptTemplate` with `MessagesPlaceholder`
- Per-session `InMemoryChatMessageHistory`
- Endpoints: `POST /chat`, `POST /chat/clear`, `GET /chat/history/{session_id}`, `GET /health`

Paired frontend: **chat-ui** (separate repo) — markdown replies, history sidebar, localStorage persistence.

---

## How the Modules Connect

```
D_1–D_2 (Python basics)
    ↓
D_3, First_Summary_Test (APIs & CLI apps)
    ↓
D_4–D_5 (ML theory & scikit-learn)
    ↓
D_6 (LLM concepts)
    ↓
D_7 → D_8 → D_9 (Gemini SDK: chat, summarize, memory)
    ↓
D_11 → D_12 (embeddings & semantic search)
    ↓
D_13 (LangChain)
    ↓
D_15 → D_16 (FastAPI → full chat API)
```

---

## Getting Started

### Requirements

- Python 3.x
- A **Gemini API key** for modules D_7 onward

Create a `.env` file in the project root (or in individual module folders):

```env
GEMINI_API_KEY=your_api_key_here
```

### Install dependencies (per module)

Most early modules use only the standard library. Modules with extra packages include their own `requirements.txt` or need manual installs:

```bash
# Example: D_3
pip install requests

# Example: D_5
pip install numpy scikit-learn

# Example: D_16
cd D_16_connect_ai_api
pip install -r requirements.txt
```

### Run examples

```bash
# Python basics
python D_1_variable_loop_fun/variable_loop_functions.py

# Gemini chat (terminal)
python D_7_Gemini_api/main.py

# LangChain chain
python D_13_langchain/main.py

# Chat API server
cd D_16_connect_ai_api
uvicorn main:app --reload
```

For the full-stack chat app, run the **D_16** API and the **chat-ui** frontend (`npm run dev` on port 3000).

---

## Tech Stack (across the project)

| Area | Tools |
|---|---|
| Language | Python 3 |
| ML | NumPy, scikit-learn |
| AI / LLM | Google Gemini (`google-genai`), LangChain |
| API | FastAPI, Uvicorn, `requests` |
| Config | `python-dotenv` |
| Frontend (D_16) | Next.js, React, Tailwind CSS |

---

## Learning Outcomes

By working through this repo on my own, I have practiced:

1. **Core Python** — functions, loops, lists, dicts, file I/O, CLI menus
2. **Working with APIs** — HTTP requests, JSON, error handling
3. **ML fundamentals** — supervised learning, overfitting, train/predict workflow
4. **scikit-learn** — linear regression and decision tree classification
5. **LLM usage** — prompts, temperature, system instructions, chat memory
6. **Embeddings** — vector representations and semantic similarity search
7. **LangChain** — prompt templates, LCEL chains, chat history
8. **Backend development** — REST APIs with FastAPI and session-based memory
9. **Full-stack integration** — connecting a Python API to a React/Next.js UI

---

## Module Quick Reference

| Folder | Run | Needs API key |
|---|---|---|
| `D_1_variable_loop_fun` | `python variable_loop_functions.py` | No |
| `D_2_list_dict_file_cli` | `python list_dict_file_cli.py` | No |
| `D_3_venv_pipe_api` | `python main.py` | No |
| `D_4_ML_basics_*` | Read `ml_basics.md` | No |
| `D_5_scikit_learn_simple_model` | `python linear_regression.py` | No |
| `D_6_LLM_basics` | Read `Note.md` | No |
| `D_7_Gemini_api` | `python main.py` | Yes |
| `D_8_text_summarizer_using_gemini` | `python main.py` | Yes |
| `D_9_Chat_bot_gemini` | `python main.py` | Yes |
| `D_11_embeddings` | `python main.py` | Yes |
| `D_12_semantic_search` | `python main.py` | Yes |
| `D_13_langchain` | `python main.py` | Yes |
| `D_15_backend` | `uvicorn main:app --reload` | No |
| `D_16_connect_ai_api` | `uvicorn main:app --reload` | Yes |
| `First_Summary_Test` | `python test.py` | No |

---

*My self-paced learning journey in Python & AI — from first loops to a LangChain-powered chat API.*
