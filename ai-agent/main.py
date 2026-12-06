import os
import sys
from dotenv import load_dotenv
from openai import OpenAI
# Cli tools
import argparse
from prompts import system_prompt


load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")



client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--v", "--verbose",dest="verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

# user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

messages = [
    {
        "role": "system",
        "content": system_prompt
    },
    {
        "role": "user", 
        "content": args.user_prompt
    }
]

response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)

if response is None:
    print("response is malformed")

if args.verbose:
    print("User prompt:", args.user_prompt)
    print("Prompt tokens:", response.usage.prompt_tokens)
    print("Response tokens:", response.usage.completion_tokens)
print("Response:")
print(response.choices[0].message.content)

def main():
    print("Hello from ai-agent!")


if __name__ == "__main__":
    main()
