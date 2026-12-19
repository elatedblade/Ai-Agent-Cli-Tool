import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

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

args = parser.parse_args()


response = client.chat.completions.create(
    model='openrouter/free',
    messages=[
        {
            "role":'user',
            "content": args.user_prompt
        }
    ]
)


if not response.usage:
    raise RuntimeError("Failed API Request!")

print("Prompt tokens:", response.usage.prompt_tokens)
print("Response tokens:", response.usage.completion_tokens)

print("Response:")
print(response.choices[0].message.content)

