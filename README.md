# Day 4: LLM APIs & Token Economics

## Project Overview

A streaming CLI chatbot built using the Groq API and Python. The chatbot maintains conversation history, streams AI responses in real time, tracks token usage, estimates API costs, logs usage into a CSV file, and implements retry handling for temporary API errors using exponential backoff.

## Features

- **Streaming Responses:** Displays AI responses progressively.
- **Conversation History:** Maintains context across multiple messages.
- **Token Tracking:** Tracks input and output tokens per API call.
- **Cost Estimation:** Calculates estimated API costs based on token usage and configured pricing.
- **CSV Logging:** Logs timestamp, model, token usage, and estimated costs.
- **Retry Mechanism:** Handles rate limits, server errors, and connection errors with exponential backoff.
- **CLI Interface:** Interactive terminal-based chatbot.
- **Exit Commands:** Supports `exit` and `quit`.

## Tech Stack

- Python
- Groq API
- OpenAI Python SDK
- python-dotenv
- CSV

## Model Used

`openai/gpt-oss-20b`

## Project Structure

```text
day-4-llm-token-economics/
├── chat.py
├── cost_log.csv
├── .env
├── .gitignore
├── README.md
├── pyproject.toml
└── .venv/
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd day-4-llm-token-economics
```

### 2. Install dependencies

```bash
uv add openai python-dotenv
```

### 3. Configure API Key

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

### 4. Run the chatbot

```bash
uv run python chat.py
```

## Token Usage and Cost Logging

Each API call records:

- Timestamp
- Model name
- Input tokens
- Output tokens
- Estimated cost in USD

The data is stored in `cost_log.csv`.

## Retry Mechanism

The chatbot uses exponential backoff for temporary API failures, including rate limits, server errors, and connection failures.

Retry wait times increase exponentially between attempts.

## Sample CSV Format

```csv
timestamp,model,input_tokens,output_tokens,estimated_cost_usd
```

## Security

- API keys are stored in `.env`.
- `.env` is excluded through `.gitignore`.
- API credentials are not committed to the repository.

## Learning Outcomes

- Integrating an LLM through an API.
- Implementing streaming responses.
- Managing conversation context.
- Understanding token usage.
- Estimating API costs.
- Logging API usage programmatically.
- Implementing exponential backoff and error handling.
- Managing API credentials securely.

## Author

Developed as part of the AI Studio Bootcamp.
