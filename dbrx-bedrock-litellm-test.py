from litellm import completion
import os

# Read credentials from environment variables
databricks_api_key = os.environ.get("DATABRICKS_API_KEY")
databricks_api_base = os.environ.get("DATABRICKS_API_BASE")

if not databricks_api_key or not databricks_api_base:
    raise ValueError("DATABRICKS_API_KEY and DATABRICKS_API_BASE environment variables must be set")

resp = completion(
    model="databricks/aws-bedrock-anthropic",
    messages=[{"role": "user", "content": "What is the capital of Netherlands?"}],
)

print(resp)
