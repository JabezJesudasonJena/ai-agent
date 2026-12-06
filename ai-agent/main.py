import os
import json
import sys
from dotenv import load_dotenv
from openai import OpenAI
# Cli tools
import argparse
from prompts import system_prompt
from functions.get_files_info import schema_get_files_info 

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

available_functions = [
    schema_get_files_info
]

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
    messages=messages,
    tools=available_functions,
)

if response is None:
    print("response is malformed")


if args.verbose:
    print("User prompt:", args.user_prompt)
    print("Prompt tokens:", response.usage.prompt_tokens)
    print("Response tokens:", response.usage.completion_tokens)

# It grabs the output from the llm
message = response.choices[0].message

if message.tool_calls:
    for tool_call in message.tool_calls:
        function_args = json.loads(tool_call.function.arguments or "{}")
        print(f"Calling function: {tool_call.function.name}({function_args})")


def main():
    print("Hello from ai-agent!")


if __name__ == "__main__":
    main()
