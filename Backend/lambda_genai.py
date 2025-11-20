import boto3
import json
import random

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("CloudFacts")

bedrock = boto3.client("bedrock-runtime")

def lambda_handler(event, context):
    response = table.scan()
    items = response.get("Items", [])

    if not items:
        return {
            "statusCode": 200,
            "body": json.dumps({"fact": "No facts available in DynamoDB."})
        }

    fact = random.choice(items)["FactText"]

    # Claude 3.5 Sonnet prompt
    messages = [{
        "role": "user",
        "content": f"Rewrite this cloud fact in a fun, witty way (1-2 sentences): {fact}"
    }]

    body = {
        "anthropic_version": "bedrock-2023-05-31",
        "messages": messages,
        "max_tokens": 100,
        "temperature": 0.7
    }

    try:
        resp = bedrock.invoke_model(
            modelId="anthropic.claude-3-5-sonnet-20240620-v1:0",
            body=json.dumps(body),
            accept="application/json",
            contentType="application/json"
        )

        result = json.loads(resp["body"].read())

        witty_fact = ""
        for block in result.get("content", []):
            if block.get("type") == "text":
                witty_fact = block["text"].strip()
                break

        if not witty_fact:
            witty_fact = fact

    except Exception as e:
        print("Bedrock error:", e)
        witty_fact = fact

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps({"fact": witty_fact})
    }
