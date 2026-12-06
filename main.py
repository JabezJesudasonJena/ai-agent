# Packages & modules
import os
import json
import sys
from dotenv import load_dotenv
from openai import OpenAI
import argparse

# System prompt
from prompts import system_prompt

# Functions
from functions.get_files_info import schema_get_files_info 
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

# function callling 
from call_function import call_function



def main():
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
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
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

    # Note to dev:
    # In testing make sure to record the no of iterations it is taking
    # TODO: Add an prompt enhancer which will reduce the no of api ai calls reducning the udget
    max_iters = 20

    for _ in range(max_iters):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )

        if response is None:
            print("response is malformed")
            return


        if args.verbose:
            print("User prompt:", args.user_prompt)
            print("Prompt tokens:", response.usage.prompt_tokens)
            print("Response tokens:", response.usage.completion_tokens)

        # It grabs the output from the llm
        message = response.choices[0].message
        messages.append(message)
        
        if message.tool_calls:
            for tool_call in message.tool_calls:
                result = call_function(tool_call, verbose=args.verbose)
                # print(result)
                messages.append(result)
        
        else:
            print(response.choices[0].message.content)
            return
if __name__ == "__main__":
    main()
