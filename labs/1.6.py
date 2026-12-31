from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.exceptions import (
    ModelAuthenticationError,
    ModelRateLimitError,
    ModelTimeoutError,
    ModelConnectionError,
    ModelAPIError,
)

load_dotenv(override=True)

model = ChatAnthropic(
    model="claude-sonnet-5-6",
    max_tokens=512,
    reasoning_effort="low",
    timeout=10,
    max_retries=2
)

prompt = """
Plan a five-day trip to Japan.
Keep it under 200 words.
"""

try:
    response = model.invoke(prompt)
    print(response.text)

except ModelAuthenticationError:
    print("Authentication failed. Check your API key.")

except ModelRateLimitError:
    print("Too many requests. Please try again later.")

except ModelTimeoutError:
    print("The request took too long. Please try again.")

except ModelConnectionError:
    print("Unable to connect to the model provider.")

except ModelAPIError:
    print("The model service is temporarily unavailable.")
