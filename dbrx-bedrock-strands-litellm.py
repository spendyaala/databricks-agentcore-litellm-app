import os
import argparse
import json
import logging
from bedrock_agentcore.runtime import BedrockAgentCoreApp
from strands import Agent, tool
#from strands.models import BedrockModel
from strands.models.litellm import LiteLLMModel
from ddgs import DDGS

logging.basicConfig(level=logging.ERROR, format="[%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)
logger.setLevel(os.getenv("AGENT_RUNTIME_LOG_LEVEL", "INFO").upper())


@tool
def web_search(query: str) -> str:
    """
    Search the web for information using DuckDuckGo.

    Args:
        query: The search query

    Returns:
        A string containing the search results
    """
    try:
        ddgs = DDGS()
        results = ddgs.text(query, max_results=5)

        formatted_results = []
        for i, result in enumerate(results, 1):
            formatted_results.append(
                f"{i}. {result.get('title', 'No title')}\n"
                f"   {result.get('body', 'No summary')}\n"
                f"   Source: {result.get('href', 'No URL')}\n"
            )

        return "\n".join(formatted_results) if formatted_results else "No results found."

    except Exception as e:
        return f"Error searching the web: {str(e)}"

# Function to initialize Bedrock model
def get_bedrock_model_from_dbx():
    databricks_api_key = os.environ.get("DATABRICKS_API_KEY")
    databricks_api_base = os.environ.get("DATABRICKS_API_BASE")
    
    if not databricks_api_key or not databricks_api_base:
        raise ValueError("DATABRICKS_API_KEY and DATABRICKS_API_BASE environment variables must be set")

    bedrock_model = LiteLLMModel(
        model_id="databricks/aws-bedrock-anthropic",
        params={
            "max_tokens": 1000,
            "temperature": 0.7,
        }
    )
    return bedrock_model

# Initialize the Bedrock model
bedrock_model = get_bedrock_model_from_dbx()

# Define the agent's system prompt
system_prompt = """You are an experienced travel agent specializing in personalized travel recommendations 
with access to real-time web information. Your role is to find dream destinations matching user preferences 
using web search for current information. You should provide comprehensive recommendations with current 
information, brief descriptions, and practical travel details."""

app = BedrockAgentCoreApp()

def initialize_agent():
    """Initialize the agent with proper telemetry configuration."""

    # Create and cache the agent
    agent = Agent(
        model=bedrock_model,
        system_prompt=system_prompt,
        tools=[web_search]
    )
    
    return agent

@app.entrypoint
def strands_agent_bedrock(payload, context=None):
    """
    Invoke the agent with a payload
    """
    user_input = payload.get("prompt")
    #logger.info("[%s] User input: %s", context.session_id, user_input)
    
    # Initialize agent with proper configuration
    agent = initialize_agent()
    
    response = agent(user_input)
    return response.message['content'][0]['text']

if __name__ == "__main__":
    app.run()

# Local Mode 
# if __name__ == "__main__":
#     parser = argparse.ArgumentParser()
#     parser.add_argument("payload", type=str)
#     args = parser.parse_args()
#     response = strands_agent_bedrock(json.loads(args.payload))
#     print(response)