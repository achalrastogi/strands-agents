from strands import Agent

model = "anthropic.claude-3-5-sonnet-20241022-v2:0"
agent = Agent(
    model=model
)

print(agent.model.config)

from strands.models import BedrockModel

# Create a BedrockModel
bedrock_model = BedrockModel(
    model_id="anthropic.claude-sonnet-4-20250514-v1:0",
    region_name="us-east-1",
    temperature=0.3,
)

agent = Agent(model=bedrock_model)

print(agent.model.config)
