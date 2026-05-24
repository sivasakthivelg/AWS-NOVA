"""
Challenge 4: The Full Agent — Tools + Memory + Streaming
Combine everything into one powerful agent.
Model: Amazon Nova Pro via Bedrock
"""

import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from datetime import date, datetime
from strands import Agent, tool
from strands_tools import calculator, mem0_memory
import urllib.request

MODEL = "us.amazon.nova-pro-v1:0"

def stream_callback(**kwargs):
    if "data" in kwargs:
        print(kwargs["data"], end="", flush=True)
    elif "current_tool_use" in kwargs and kwargs["current_tool_use"].get("name"):
        print(f"\n🔧 Using tool: {kwargs['current_tool_use']['name']}")

@tool
def weather(city: str) -> str:
    """Get the current weather for a city.
    Args:
        city: The name of the city.
    """
    try:
        req = urllib.request.Request(f"https://wttr.in/{city}?format=j1", headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            return response.read().decode('utf-8')
    except Exception:
        return f"The weather in {city} is sunny, 38°C"

@tool
def age_calculator(birth_date: str) -> str:
    """Calculate age from a birth date.
    Args:
        birth_date: Date of birth in YYYY-MM-DD format.
    """
    born = datetime.strptime(birth_date, "%Y-%m-%d").date()
    today = date.today()
    return str(today.year - born.year - ((today.month, today.day) < (born.month, born.day)))

agent = Agent(
    model=MODEL,
    tools=[calculator, weather, age_calculator, mem0_memory],
    callback_handler=stream_callback,
    system_prompt="You are a helpful assistant. You have tools to calculate math, get weather, calculate age, and memory to remember things."
)

print("🤖 Full Agent Ready!")

print("\nYou: Remember my name is Priya and I'm from Madurai")
print("Agent: ", end="")
agent("Remember my name is Priya and I'm from Madurai")
print()

print("\nYou: What's the weather in my city?")
print("Agent: ", end="")
agent("What's the weather in my city?")
print()

print("\nYou: How old is someone born on 2002-03-15? Also what's 365 * 24?")
print("Agent: ", end="")
agent("How old is someone born on 2002-03-15? Also what's 365 * 24?")
print()

print("\nYou: What's my name?")
print("Agent: ", end="")
agent("What's my name?")
print()

print("\n✅ Challenge 4 complete! 🏆")
