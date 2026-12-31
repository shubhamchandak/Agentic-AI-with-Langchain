from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
import os

load_dotenv(override=True)


def main():
    agent = create_agent(model='anthropic:claude-sonnet-4-6', tools=[get_weather], system_prompt="You are a helpful weather assistant")
    response = agent.invoke({"messages": [
        {
            "role": "user",
            "content": "Whats the weather in Tokyo?"
        }
    ]})
    print(response['messages'][-1].text)

@tool
def get_weather(city: str) -> str:
    """Get the current weather for the given city"""
    return f"It is currently 28°C in {city}"

if __name__ == "__main__":
    main()

