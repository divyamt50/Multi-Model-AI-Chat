# Multi-Model-AI-Chat

A collection of small Python projects exploring LLMs, multi-model conversations, and API integrations using LangChain, LiteLLM, OpenAI-compatible APIs, and Groq.

## Project Structure

```
.
├── litellm_one.py
├── main.py
├── multi_model_conversation.py
├── odysseus.txt
├── README.md
├── pyproject.toml
└── uv.lock
```

---

## Projects

### 1. `main.py`

A basic introduction to interacting with Large Language Models using Python.

Features:
- Load API keys using `python-dotenv`
- Send prompts to an LLM
- Receive and print responses
- Demonstrates the basic request-response workflow

---

### 2. `litellm_one.py`

Demonstrates how to use **LiteLLM** as a unified interface for multiple LLM providers.

Features:
- Provider-independent API
- Easy model switching
- OpenAI-compatible interface
- Works with providers like:
  - Groq
  - OpenAI
  - Gemini
  - Anthropic
  - OpenRouter

---

### 3. `multi_model_conversation.py`

A fun experiment where two language models converse with each other.

Current setup:
- One model is argumentative.
- The other is polite and agreeable.

Workflow:

1. Initialize two different system prompts.
2. Maintain conversation history for both models.
3. Generate a reply from Model A.
4. Feed that reply into Model B.
5. Continue the conversation for multiple turns.

This demonstrates:
- Prompt engineering
- Conversation memory
- Multi-agent interaction
- OpenAI-compatible APIs

---

### 4. `odysseus.txt`

A sample knowledge source used for **Question Answering**.

The application sends the contents of this text file as context in the prompt to the Groq API along with the user's question.

The model answers **only using the provided context**, making it a simple Retrieval-Augmented Generation (RAG) style example without embeddings or vector databases.

Example:

```
Context:
<contents of odysseus.txt>

Question:
Who is Odysseus?

Answer:
...
```

---

## Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd langchain-basics
```

Install dependencies using **uv**:

```bash
uv sync
```

or with pip:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_BASE_URL=https://api.groq.com/openai/v1

GOOGLE_API_KEY=your_google_api_key
OPENAI_API_KEY=your_openai_api_key
```

Only the API key corresponding to the provider you're using is required.

---

## Technologies Used

- Python 3.12+
- LiteLLM
- OpenAI Python SDK
- Groq API
- Google Gemini API
- python-dotenv
- uv

---

## Learning Objectives

This repository explores:

- Prompt engineering
- Chat completion APIs
- Multi-agent conversations
- OpenAI-compatible clients
- LiteLLM
- Context-based Question Answering
- Environment variable management
- Python project structure

---

## Future Improvements

- LangChain integration
- Retrieval-Augmented Generation (RAG)
- Vector databases
- Conversation memory
- Tool calling
- Streaming responses
- Multi-provider benchmarking

---

## License

This project is intended for educational and experimentation purposes.
