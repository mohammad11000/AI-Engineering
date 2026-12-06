# AI-Engineering: Terminal Chatbot

A simple command-line chatbot built with Python. It talks to the `openai/gpt-oss-20b` model through the [Groq](https://groq.com/) API (using the OpenAI-compatible SDK), streams replies in real time, keeps conversation memory under control, and tracks token usage and estimated cost.

## Features

- **Streaming responses**: the answer is printed token by token as it is generated.
- **Conversation memory**: the full message history is sent with each request, so the bot remembers earlier turns.
- **Automatic summarization**: every 5 turns, the earliest messages are summarized by the model and replaced with a short summary to keep the context small.
- **Token counting**: user input is tokenized locally with the model's Hugging Face tokenizer.
- **Usage limits**: very long inputs are rejected, and the session ends when the total token budget is exceeded.
- **Cost report**: when you exit, the bot prints the conversation, total tokens used, and an estimated cost in USD.

## Requirements

- Python 3.13
- [Pipenv](https://pipenv.pypa.io/) (`pip install pipenv`)
- A free Groq API key: https://console.groq.com/keys
- A Hugging Face access token: https://huggingface.co/settings/tokens

## Installation

```bash
git clone https://github.com/mohammad11000/AI-Engineering.git
cd AI-Engineering
pipenv install
```

## Configuration

Create a file named `.env` in the project root (you can copy `.env.example`):

```env
Groq_Api_key=your_groq_api_key_here
HF_TOKEN=your_huggingface_token_here
```

> **Never commit your `.env` file.** It is already listed in `.gitignore`.

## Usage

```bash
pipenv run python chat_bot.py
```

Then type your messages at the `You:` prompt. Type `exit` or `quit` to end the chat and see the usage report.

```
Welcome to the Chat Bot! Type 'exit' or 'quit' to end the chat.
You: Hello!
Hi there! How can I help you today?
You: exit
Exiting the chat. Goodbye!
```

## How It Works

| Method | Purpose |
| --- | --- |
| `chat()` | Main loop: reads input, checks token limits, calls `chat_bot()`. |
| `chat_bot()` | Sends the history to the model, streams the reply, and records token usage. |
| `summarize_messages()` | Every 5 turns, compresses the oldest messages into a summary. |
| `trim_messages()` | Helper that keeps only the most recent messages. |
| `report()` | Prints the conversation, total tokens, and estimated cost. |

## Current Limits

These values are hardcoded in `chat_bot.py` and can be changed to suit your needs:

- Maximum input length: 10 tokens per message
- Maximum session budget: 10,000 tokens
- Maximum reply length: 1,000 tokens
- Cost estimate: $0.05 per 1M input tokens and $0.08 per 1M output tokens (check Groq's pricing page for current rates)

## Project Structure

```
AI-Engineering/
├── chat_bot.py       # Chatbot implementation
├── Pipfile           # Dependencies
├── Pipfile.lock      # Locked dependency versions
├── .env.example      # Template for environment variables
├── .gitignore        # Files excluded from version control
└── README.md
```

## License

This project is for learning purposes. Add a license of your choice (for example MIT) if you want others to reuse it.
