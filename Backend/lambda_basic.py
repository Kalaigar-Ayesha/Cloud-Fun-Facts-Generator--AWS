import json
import random

def lambda_handler(event, context):
    facts = [
        "AWS S3 was launched in 2006.",
        "Cloud computing can save up to 30% on IT costs.",
        "Netflix runs a huge part of its infrastructure on AWS.",
        "AWS offers more than 200 services.",
        "AWS Lambda started the serverless trend in 2014."
    ]

    fact = random.choice(facts)

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"fact": fact})
    }
