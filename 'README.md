# Strands Agents Workshop

This repository contains a workshop on building AI agents using the Strands Agents framework. It's designed as part of the AIForBharat Week 4 program, providing hands-on experience with agent development, tool integration, and model providers.

## Project Overview

Strands Agents is a framework for creating intelligent agents that can perform multi-step tasks, integrate with various language models, and use tools to accomplish goals. This workshop guides you through foundational concepts and practical implementations across three labs.

## Project Structure

```
strands-agents/
├── README.md
├── requirements.txt
├── .gitignore
└── Foundation/
    ├── Lab-1/
    │   ├── __init__.py
    │   ├── async_iterators.py
    │   ├── callback_handlers.py
    │   ├── first-tool.py
    │   ├── learning.md
    │   ├── logging_example.py
    │   ├── model_provider_example.py
    │   ├── recipe_bot_agent.py
    │   └── sample.py
    ├── Lab-2/
    │   ├── __init__.py
    │   ├── file_ops_agent.py
    │   ├── learning.md
    │   └── agent_workspace/
    └── Lab-3/
        ├── cleanup.sh
        ├── connecting-with-aws-services.py
        ├── create_booking.py
        ├── delete_booking.py
        ├── deploy_prereqs.sh
        ├── requirements.txt
        └── prereqs/
            ├── dynamodb.py
            ├── knowledge_base.py
            ├── prereqs_config.yaml
            └── kb_files/
```

### Labs Description

#### Lab-1: Foundation Level — Strands Agents
Introduces core concepts of Strands Agents, including:
- What an agent is and how it differs from simple function calls
- Model providers and their role
- Creating and using tools
- Streaming vs non-streaming execution
- Basic agent examples like a recipe bot

#### Lab-2: Model Providers
Focuses on different model providers available in Strands:
- AWS Bedrock integration
- Ollama for local models
- LiteLLM as a universal adapter for various LLM services
- How to configure and switch between providers

#### Lab-3: Advanced Integrations
Covers advanced agent capabilities:
- Connecting with AWS services
- Booking system implementation using DynamoDB
- Knowledge base integration
- Deployment prerequisites and cleanup scripts

## Prerequisites

- Python 3.8 or higher
- Virtual environment (recommended)
- AWS account (for Lab-3, if using AWS services)
- Ollama (optional, for local model testing)

## Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd strands-agents
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

   For Lab-3 specific dependencies:
   ```bash
   cd Foundation/Lab-3
   pip install -r requirements.txt
   ```

## Usage

Each lab contains example scripts and learning materials. Start with Lab-1 and progress through the labs sequentially.

### Running Examples

Navigate to each lab directory and run the Python scripts:

```bash
# Lab-1 examples
cd Foundation/Lab-1
python first-tool.py
python recipe_bot_agent.py

# Lab-2 examples
cd ../Lab-2
python file_ops_agent.py

# Lab-3 examples (requires AWS setup)
cd ../Lab-3
python connecting-with-aws-services.py
```

### Learning Materials

Each lab includes a `learning.md` file with key concepts and cheat sheets for quick reference.

## Key Concepts Covered

- **Agents**: Multi-step reasoning entities that use tools and LLMs
- **Tools**: Deterministic functions that agents can call
- **Model Providers**: Adapters for different LLM backends (Bedrock, Ollama, LiteLLM)
- **Streaming**: Real-time response generation
- **AWS Integration**: Using cloud services in agent workflows
- **Knowledge Bases**: Integrating external knowledge sources

## Dependencies

Main dependencies include:
- `strands-agents`: Core agent framework
- `strands-agents-tools`: Additional tools
- `ddgs`: DuckDuckGo search integration
- `PyPDF2`: PDF processing
- `requests`: HTTP requests
- `aiohttp`: Asynchronous HTTP

## Contributing

This is a workshop repository. For questions or improvements, please refer to the AIForBharat program guidelines.

## License

See the main Strands repository for licensing information.
https://github.com/strands-agents/samples
