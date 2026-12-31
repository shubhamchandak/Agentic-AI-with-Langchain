from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

load_dotenv(override=True)

model = ChatAnthropic(
    model="claude-sonnet-5-6",
    max_tokens=512,
    reasoning_effort="low"
)

prompt = """
Plan a five-day trip to Japan.
Include one attraction and one food recommendation for each day.
Keep it under 200 words.
"""

full_response = ""
for chunk in model.stream(prompt):
    print(chunk.text, end="", flush=True)
    full_response += chunk.text

print()
