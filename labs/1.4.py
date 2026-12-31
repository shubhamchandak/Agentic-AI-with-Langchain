from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

load_dotenv(override=True)

model = ChatAnthropic(
    model="claude-sonnet-5-6",
    max_tokens=512,
    reasoning_effort="low"
)

response = model.invoke(
    "Translate 'Good Morning' into French. "
    "Only give the translation"
)

usage = response.usage_metadata

if not usage:
    raise ValueError("Token count unavailable")

input_tokens = usage["input_tokens"]
output_tokens = usage["output_tokens"]

input_cost = input_tokens * 2 / 1000000      ## assuming $2 per million input tokens
output_cost = output_tokens * 10 / 1000000   ## assuming $10 per million output tokens

total_cost = input_cost + output_cost

print(response.text)
print(f"Input tokens: {input_tokens}")
print(f"Output tokens: {output_tokens}")
print(f"Total tokens: {usage['total_tokens']}")
print(f"Estimated cost: ${total_cost:.6f}")
