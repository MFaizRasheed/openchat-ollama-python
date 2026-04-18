# Your FIRST AI Program - Talk to a Local LLM!

from ollama import chat
from ollama import ChatResponse

# Send a message to Gemma 3 running locally on your machine
response: ChatResponse = chat(
    model='qwen3.5:cloud',
    messages=[
        {
            'role': 'user',
            'content': 'Why is the sky blue?',
        },
    ],
)

# Method 1: Dictionary-style access
print("Response (dict style):")
print(response['message']['content'])

print("\n" + "=" * 50 + "\n")

# Method 2: Object attribute access (cleaner!)
print("Response (attribute style):")
print(response.message.content)