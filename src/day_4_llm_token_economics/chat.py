import os
import csv
import time
from datetime import datetime

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError, APIStatusError, APIConnectionError

# Load environment variables
load_dotenv()

# Initialize Groq client
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"

# Pricing placeholders (USD per million tokens)
INPUT_COST_PER_MILLION = 0.0
OUTPUT_COST_PER_MILLION = 0.0

LOG_FILE = "cost_log.csv"


# Retry API requests with exponential backoff
def create_stream_with_retry(messages, max_retries=5):

    for attempt in range(max_retries):
        try:
            return client.chat.completions.create(
                model=MODEL,
                messages=messages,
                stream=True,
                stream_options={"include_usage": True}
            )

        except (RateLimitError, APIStatusError, APIConnectionError) as e:

            # Do not retry permanent client errors
            if isinstance(e, APIStatusError):
                if e.status_code < 500 and e.status_code != 429:
                    raise

            if attempt == max_retries - 1:
                raise

            wait_time = 2 ** attempt

            print(f"\nAPI error: {e}")
            print(f"Retrying in {wait_time} seconds...")
            time.sleep(wait_time)


# Initialize conversation history
messages = [
    {"role": "system", "content": "You are a helpful AI assistant."}
]

print("=" * 50)
print("      STREAMING AI CHATBOT")
print("=" * 50)
print("Type 'exit' or 'quit' to stop.\n")


# Chat loop
while True:

    user_input = input("You: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("\nChatbot closed.")
        break

    if not user_input:
        continue

    messages.append({"role": "user", "content": user_input})

    print("\nAI: ", end="", flush=True)

    try:

        stream = create_stream_with_retry(messages)

        assistant_reply = ""
        input_tokens = 0
        output_tokens = 0

        # Stream response
        for chunk in stream:

            if chunk.choices and chunk.choices[0].delta.content:
                text = chunk.choices[0].delta.content
                print(text, end="", flush=True)
                assistant_reply += text

            # Capture token usage from final chunk
            if chunk.usage:
                input_tokens = chunk.usage.prompt_tokens
                output_tokens = chunk.usage.completion_tokens

        print("\n")

        # Store assistant response in history
        messages.append({
            "role": "assistant",
            "content": assistant_reply
        })

        # Calculate estimated API cost
        estimated_cost = (
            (input_tokens / 1_000_000) * INPUT_COST_PER_MILLION
            + (output_tokens / 1_000_000) * OUTPUT_COST_PER_MILLION
        )

        # Display token usage
        print("-" * 40)
        print(f"Input tokens: {input_tokens}")
        print(f"Output tokens: {output_tokens}")
        print(f"Estimated cost: ${estimated_cost:.8f}")
        print("-" * 40)

        # Log to CSV
        file_exists = os.path.exists(LOG_FILE)

        with open(LOG_FILE, "a", newline="", encoding="utf-8") as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "timestamp",
                    "model",
                    "input_tokens",
                    "output_tokens",
                    "estimated_cost_usd"
                ])

            writer.writerow([
                datetime.now().isoformat(),
                MODEL,
                input_tokens,
                output_tokens,
                estimated_cost
            ])

    except Exception as e:

        print(f"\nError: {e}")

        # Remove failed user request from history
        messages.pop()

        print("Request failed. Please try again.\n")