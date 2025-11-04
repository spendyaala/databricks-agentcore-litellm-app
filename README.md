# Databricks LiteLLM Integration on Amazon Bedrock AgentCore Runtime

This gitrepo demonstrates on how to leverage Databricks hosted FM serving endpoints by any business application running on Amazon Web Services compute infrastructure. 
In this case, an Agentic AI application is developed locally, deployed on Amazon Bedrock AgentCore Runtime. This application invokes an LLM that is hosted on Databricks via LiteLLM framework.

## About Databricks
Databricks, founded in 2013, is a tech company that makes data and AI accessible across organizations through its Data Intelligence Platform. Built on their lakehouse architecture, it allows both technical and non-technical users to work with data efficiently. The company was started by the creators of Apache Spark, Delta Lake, MLflow, and Unity Catalog.

## About Amazon Bedrock AgentCore Runtime

Amazon Bedrock AgentCore Runtime is a secure, serverless runtime designed for deploying and scaling AI agents and tools in production environments. It supports any frameworks, models, and protocols, enabling developers to transform local prototypes into production-ready solutions with minimal code changes. AgentCore provides session isolation, automatic scaling, and seamless integration with AWS services, making it ideal for hosting containerized AI tools like MCP servers. The runtime handles HTTP server details, authentication, and infrastructure management, allowing developers to focus on their agent's core functionality while ensuring enterprise-grade security and reliability.

This project demonstrates how to deploy and interact with Elastic's Model Context Protocol (MCP) server on Amazon Bedrock AgentCore Runtime. The implementation showcases how to transform local MCP prototypes into production-ready solutions with minimal code changes.

## Prerequisites

### AWS Requirements
- AWS Account with appropriate permissions
- AWS CLI configured with credentials
- Access to Amazon Bedrock AgentCore service
- Amazon ECR repository access

#### AWS Account Setup
- Active AWS account with access to Amazon Bedrock 
- AWS CLI installed and configured 

```shell
# Set environment variables (temporary)
export AWS_ACCESS_KEY_ID=your_access_key_id
export AWS_SECRET_ACCESS_KEY=your_secret_access_key
export AWS_REGION=us-west-2

# Or configure AWS CLI (permanent)
aws configure
```

#### Databricks Setup
- Active Databricks account with access to serving endpoints
- Set up Databricks credentials:

To get the Databricks API Key, 
- login in to your Databricks on AWS account.
- click on your name on the top right hand side corner.
- Click on "Settings" ==> "Developer" and "Manage" under "Access tokens.

![Databricks API Key](./imgs/databrick-apikey.png)

For the databricks API Base, simply get it from the model that you have deployed in Databricks console under "Serving endpoints" in the Left Hand Navigation Bar. 
Copy the serving endpoint, but ensure that the `DATABRICKS_API_BASE` is upto "serving-endpoints" as shown below in the example. 

```shell
# Set Databricks environment variables (required)
export DATABRICKS_API_KEY=your_databricks_api_key
export DATABRICKS_API_BASE=https://your-workspace.cloud.databricks.com/serving-endpoints
```

### Local Development Environment
- **Python 3.10+** with pip3
- **Docker** installed and running
- **Git** for cloning repositories
- **AWS CLI** configured with proper credentials

### Required AWS Permissions
Your AWS credentials need the following permissions:
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
               "iam:*",
                "ecr:*",
                "bedrock-agentcore:*",
                "sts:GetCallerIdentity"
                "codebuild:CreateProject",
                "codebuild:DeleteProject",
                "codebuild:BatchGetBuilds",
                "codebuild:StartBuild",
                "s3:CreateBucket",
                "s3:PutObject",
                "s3:GetObject",
                "s3:DeleteObject",
                "s3:ListBucket"                                
            ],
            "Resource": "*"
        }
    ]
}
```

## Setup and Installation

0. Clone this repo and change directory in to the app folder.

```bash
git clone https://github.com/spendyaala/databricks-agentcore-litellm-app.git
cd databricks-agentcore-litellm-app
```

1. Set up required environment variables:
   ```bash
   # Set Databricks credentials (required)
   export DATABRICKS_API_KEY=your_databricks_api_key
   export DATABRICKS_API_BASE=https://your-workspace.cloud.databricks.com/serving-endpoints
   ```

2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   ```

3. Activate the virtual environment:
   ```bash
   source venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip3 install -r requirements.txt
   ```

## Running the app locally

Run the application (locally):
   ```bash
   python dbrx-bedrock-test.py
   ```

## Deploygin and running the app on Amazon Bedrock AgentCore Runtime

Make sure Amazon Bedrock AgentCore Runtime CLI is enabled.
```
agentcore --help
```

Configure Agentcore for your Agentic AI application.
```
agentcore configure -n "databricks_bedrock_strands_litellm" -e "dbrx-bedrock-strands-litellm.py" -rf "requirements.txt" -r "us-west-2"
```

Deploy the app on AgentCore Runtime
```
agentcore launch --env DATABRICKS_API_KEY=your_databricks_api_key --env DATABRICKS_API_BASE="https://your-workspace.cloud.databricks.com/serving-endpoints"
```

Finally invoke the app with an inferencing prompt.
```
agentcore invoke '{"prompt": "I am planning a weekend trip to Orlando, Florida. What are the best times to visit and what are the must-visit places and local food I should try?"}'
```

The output could look like this:
```

Response:
Based on the search results, I can provide you with comprehensive information about visiting Orlando:

Best Times to Visit:
- March to May is considered the optimal time to visit Orlando, offering:
  * Pleasant weather (temperatures in high 50s to high 80s)
  * Reasonable prices on accommodations and travel
  * Less crowded than peak seasons
- January to April is also excellent for comfortable weather
- Avoid:
  * June through November (hurricane season)
  * Mid-June to mid-September (hottest weather)
  * March-April spring break crowds
  * Holiday weekends and school breaks (higher prices)

Must-Visit Places:
1. Theme Parks:
- Universal Studios Florida
- Walt Disney World Resort
- LEGOLAND (great for families with younger children)

2. Other Attractions:
- ICON Park
- Orlando Science Center
- International Drive (I-Drive) area

Local Food and Dining:
1. Visit Orlando's Magical Dining (if your trip coincides with this annual event)
2. International Drive offers diverse dining options
3. Local Restaurant Areas:
- Winter Park area (known for upscale dining)
- Restaurant Row on Sand Lake Road
- Downtown Orlando for local eateries

Practical Tips:
1. Book accommodations in advance, especially during peak seasons
2. Consider purchasing theme park tickets online beforehand
3. Plan indoor activities during afternoon hours (especially in summer)
4. Use Orlando's I-RIDE trolley service or rideshare services for transportation

Would you like more specific information about any of these aspects, such as detailed theme park recommendations or specific restaurant suggestions? I can search for more detailed information based on 
your interests.
```

## Deactivating the Virtual Environment

When you're done, deactivate the virtual environment:
```bash
deactivate
```
