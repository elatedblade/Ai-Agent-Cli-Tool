import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions

def generate_content(client, messages):
    return client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        # temperature=0,
        tools=available_functions
    )


load_dotenv()

api_key = os.environ.get("OPENROUTER_API_KEY")

if not api_key:
    raise RuntimeError("OPENROUTER_API_KEY is not set. Add it to your .env file.")

client = OpenAI(
    base_url='https://openrouter.ai/api/v1',
    api_key=api_key
)

parser = argparse.ArgumentParser(description="ChatBot")
parser.add_argument("user_prompt", type=str, help="User Prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

args = parser.parse_args()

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

response = generate_content(client, messages)

message = response.choices[0].message


if not response.usage:
    raise RuntimeError("Failed API Request!")

if args.verbose:
    print("User prompt:", args.user_prompt)
    print("Prompt tokens:", response.usage.prompt_tokens)
    print("Response tokens:", response.usage.completion_tokens)
    
if message.tool_calls:
    for tool_call in message.tool_calls:
        function_args = json.loads(tool_call.function.arguments or {})
        print(f"Calling function: {tool_call.function.name}({function_args})")

print("Response:")
print(response.choices[0].message.content)

