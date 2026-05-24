"""
Challenge 3: Agent with Persistent Memory
Give your agent memory that survives restarts using FAISS.
Model: Amazon Nova Pro via Bedrock
"""

import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from strands import Agent
from strands_tools import mem0_memory

MODEL = "us.amazon.nova-pro-v1:0"

# TODO 2: Create an agent with mem0_memory tool
agent = Agent(model=MODEL, tools=[mem0_memory], system_prompt="You are a helpful assistant. Store and recall user preferences.")

print("🧠 Memory Agent Ready!")
print("Automated Test:\n")

print("You: Remember that my name is Ravi and I love biryani")
response = agent("Remember that my name is Ravi and I love biryani")
print(f"Agent: {response}\n")

print("You: What's my name and what food do I like?")
response = agent("What's my name and what food do I like?")
print(f"Agent: {response}\n")

print("\n✅ Challenge 3 complete!")
