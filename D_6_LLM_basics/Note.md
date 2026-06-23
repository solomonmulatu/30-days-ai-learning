

## 🧠 What is an LLM?
At its core, an LLM is a complex statistical engine that has been trained on vast amounts of text data. It doesn't "know" facts in the human sense; instead, it is a master of **pattern recognition** and **probability**.

### How it works: Next-Token Prediction
LLMs work by predicting the most probable next "token" (part of a word) in a sequence.
* **Input:** "The coffee shop is in..."
* **Model:** Calculates probabilities for the next word (e.g., "Addis", "the", "town").
* **Output:** Generates the most statistically likely continuation based on its training.

## 🛠 Core Concepts
* **Tokens:** LLMs don't read words; they read "tokens." 1,000 tokens is roughly 750 words. Understanding this is crucial for managing costs and context limits.
* **Context Window:** The "short-term memory" of the model. This is the maximum number of tokens the model can "see" at once (Input + Output). If your prompt + data exceeds this, the model "forgets" the beginning.
* **Temperature:** A parameter that controls creativity.
    * *Low (e.g., 0.1):* Precise, deterministic, good for data extraction.
    * *High (e.g., 0.9):* Creative, varied, good for brainstorming marketing copy.

## 🚀 Key Takeaways for Application Building
1.  **Prompt Engineering is the Interface:** You don't "program" an LLM with code; you "program" it with instructions (Prompts).
2.  **Garbage In, Garbage Out:** The quality of the output is directly proportional to the clarity and detail of the input.
3.  **Limitations:** LLMs can "hallucinate" (confidently state incorrect information). Always verify critical business data.

## 📚 Resources Learned
* **Prompting Guide:** Learned how to structure system vs. user instructions.
* **Tokenization:** Learned how text is broken down into numbers for processing.
* **Model Parameters:** Explored adjusting settings like Temperature and Top-P to refine responses.

---
*Created as part of the 14-Day AI Journey.*
"""

with open("Day_06_LLM_Basics.md", "w", encoding="utf-8") as f:
    f.write(readme_content)