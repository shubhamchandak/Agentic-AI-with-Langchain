from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

load_dotenv(override=True)

prompt = (
    "Translate 'Good morning' into 3 languages. "
    "For each, give the language, translation "
    "and a short usage tip."
)

for limit in [64, 512]:
    model = ChatAnthropic(
        model='claude-sonnet-5-6', 
        max_tokens=limit,
        reasoning_effort="low"
        )
    
    response = model.invoke(prompt)

    print(f"\nMax tokens: {limit}")
    print(response.text)
    print("Stop reason:", response.response_metadata["stop_reason"])
    print('-' * 50)