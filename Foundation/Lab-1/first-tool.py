from strands import Agent, tool
from strands_tools import calculator # Import the calculator tool

# Create a custom tool 
@tool
def weather():
    """ Get weather """ # Dummy implementation
    return "sunny"

agent = Agent(
    model="anthropic.claude-3-5-sonnet-20241022-v2:0",  # Optional: Specify the model ID
    tools=[calculator, weather],
    system_prompt="You're a helpful assistant. You can do simple math calculation, and tell the weather. Give the responce once.")

#response = agent("write a table of 73. and weahter for sydney today.")
#print(response)

# Directly using the calculator tool
result = agent.tool.calculator(expression="sin(x)", mode="derive", wrt="x", order=2)
print(result)

# Example usage of the agent with the calculator tool
response = agent("What is the derivative of sin(x) with respect to x, order 2?")
#print(response)