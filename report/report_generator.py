import boto3
import json
from config import AWS_REGION

bedrock = boto3.client("bedrock-runtime", region_name=AWS_REGION)

model_id = "amazon.nova-lite-v1:0"


def generate_compliance_report(findings):

    prompt = f"""
You are a senior GDPR compliance auditor.

Analyze the following AWS S3 compliance findings:

{findings}

Provide:
1. Overall risk posture
2. Business impact explanation
3. Prioritized remediation steps
4. Executive summary
"""

    body = {
        "messages": [
            {
                "role": "user",
                "content": [
                    {"text": prompt}
                ]
            }
        ],
        "inferenceConfig": {
            "maxTokens": 512,
            "temperature": 0.7,
            "topP": 0.9
        }
    }

    response = bedrock.invoke_model(
        modelId=model_id,
        body=json.dumps(body)
    )

    response_body = json.loads(response["body"].read())

    return response_body["output"]["message"]["content"][0]["text"]