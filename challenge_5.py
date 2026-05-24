"""
Challenge 5 (Innovate): Build Your Own MCP-Powered Agent
Agent Name: AWS Docs Expert 🚀

This is a simple but powerful agent that connects to the AWS Documentation MCP server.
It allows you to chat with an AWS expert that can search real AWS documentation!
"""

import os
# Bypass tool consent so we don't have to confirm every tool call
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from strands import Agent
from strands.tools.mcp import MCPClient
from mcp import StdioServerParameters, stdio_client

# Define our Bedrock model
MODEL = "us.amazon.nova-pro-v1:0"

# Setup the MCP Server parameters
# Make sure you have installed it first: pip install awslabs.aws-documentation-mcp-server
mcp_server_params = StdioServerParameters(command="awslabs.aws-documentation-mcp-server")

def main():
    print("🚀 Connecting to AWS Documentation MCP Server...")
    
    # Create the MCP Client
    client = MCPClient(lambda: stdio_client(mcp_server_params))
    
    # We use a context manager ('with') to ensure the server starts and stops cleanly
    with client:
        # Load the tools from the server
        aws_tools = client.list_tools_sync()
        
        print(f"✅ Loaded {len(aws_tools)} tools from MCP server.")
        
        # Create our agent
        agent = Agent(
            model=MODEL,
            tools=aws_tools,
            system_prompt=(
                "You are an AWS Cloud Expert. You have access to AWS documentation tools. "
                "Whenever the user asks about AWS, use your tools to search the docs and "
                "provide an accurate, concise answer."
            )
        )
        
        print("\n🤖 AWS Expert Ready! Type 'quit' to exit.")
        print("Try: 'What is Amazon S3?' or 'How do I use AWS Lambda?'\n")

        # Interactive chat loop
        while True:
            try:
                user_input = input("You: ").strip()
                if not user_input:
                    continue
                if user_input.lower() in ("quit", "exit", "q"):
                    print("Bye! 👋")
                    break

                print("\nAgent: ", end="", flush=True)
                
                # Send the message to the agent
                response = agent(user_input)
                print(response)
                print()
                
            except KeyboardInterrupt:
                print("\nBye! 👋")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}\n")

if __name__ == "__main__":
    main()
