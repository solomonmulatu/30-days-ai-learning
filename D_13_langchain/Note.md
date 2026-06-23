
## What is LangChain?
Think of LangChain as the "glue" for your AI applications. Instead of writing custom code to handle prompts, chat memory, and model connections, LangChain provides a standardized way to build "chains"—pipelines where data flows from your input to the AI and back.

## Why use it?
* **Model Agnostic:** You can switch between Gemini, OpenAI, Anthropic, or local models (like Llama) by changing just one line of code.
* **LCEL (LangChain Expression Language):** Uses the `|` pipe operator to connect components (Prompt `|` Model), making your code readable and clean.
* **Memory Management:** Automatically handles the "state" of conversations, so your AI "remembers" context without you having to manually send the whole chat history every time.
* **Modular:** The core framework is separate from specific model "integrations," so you only install what you need.

## Core Concepts
1.  **Core Module:** The framework "engine" that manages piping (`|`), memory, and prompt templates.
2.  **Integrations:** The "drivers" (e.g., `langchain-google-genai`) that allow the core framework to talk to specific AI models.

## Getting Started

### 1. Installation
Install the core engine and the specific integration for Gemini:
```bash
pip install langchain langchain-google-genai