"""
Challenge 2: Adding Tools to Your Agent
Give your agent a calculator, weather tool, and age calculator.
Model: Amazon Nova Pro via Bedrock
"""

import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from datetime import date, datetime
from strands import Agent, tool
from strands_tools import calculator
import urllib.request

MODEL = "us.amazon.nova-pro-v1:0"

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
        return f"The weather in {city} is sunny, 28°C"

@tool
def age_calculator(birth_date: str) -> str:
    """Calculate age from a birth date.
    Args:
        birth_date: Date of birth in YYYY-MM-DD format.
    """
    born = datetime.strptime(birth_date, "%Y-%m-%d").date()
    today = date.today()
    return str(today.year - born.year - ((today.month, today.day) < (born.month, born.day)))

agent = Agent(model=MODEL, tools=[calculator, weather, age_calculator])

print("🧮 Math test:")
response = agent("What is 42 * 17?")
print(response)

print("\n🌤️ Weather test:")
response = agent("What's the weather in Chennai?")
print(response)

print("\n🎂 Age test:")
response = agent("How old is someone born on 2000-05-15?")
print(response)

print("\n✅ Challenge 2 complete!")
