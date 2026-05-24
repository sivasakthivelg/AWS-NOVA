"""
Challenge 1: Your First AI Agent
Build a simple agent using Strands SDK + Ollama (runs locally!)
"""

from strands import Agent
from strands.models.ollama import OllamaModel

# TODO 3: Create an OllamaModel instance
ollama_model = OllamaModel(host="http://localhost:11434", model_id="llama3.2:3b")

# TODO 4: Create an Agent with the ollama_model
agent = Agent(model=ollama_model, tools=[], system_prompt="You are a helpful assistant. Be brief.")

# TODO 5: Ask the agent a question and print the response
print("🤖 Agent: ", end="")
try:
    response = agent("Tell me a fun fact about Python programming")
    print(response)
except Exception as e:
    print(f"Error connecting to Ollama: {e}\nMake sure 'ollama serve' is running!")

print("\n✅ Challenge 1 complete!")
