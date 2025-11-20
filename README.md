#  Cloud Fun Facts Generator

A full-stack serverless project built using AWS Lambda, API Gateway, DynamoDB, Amazon Bedrock, and Amplify.

This application returns fun cloud computing facts through a serverless backend and a beautiful Amplify-hosted frontend. Facts can also be transformed into witty responses using Generative AI.

---

# 🚀 Features

* Serverless backend using AWS Lambda
* REST API using API Gateway
* Dynamic fact storage with DynamoDB
* Witty AI responses powered by Amazon Bedrock (Claude 3.5 Sonnet)
* Fully responsive frontend UI
* Hosted globally using AWS Amplify
* Low-cost, fully managed, scalable architecture

---

#  Architecture

<img width="582" height="414" alt="image" src="https://github.com/user-attachments/assets/2e9225d8-9dba-497b-bb93-159251b4c2af" />


---

#  How to Build This Project in AWS Console

Follow these steps EXACTLY inside the AWS Console. No CLI required.

---

# ⭐ Stage 1: Backend — Lambda + API Gateway

## 1. Create Lambda Function

1. Open **AWS Console** → Search "**Lambda**"
2. Click **Create function**
3. Choose **Author from scratch**
4. Set:

   * Name: `CloudFunFacts`
   * Runtime: Python 3.12 or newer
   * Permissions: *Create new role with basic Lambda permissions*
5. Click **Create function**

---

## 2. Add Basic Lambda Code

Replace default code with:

```python
import json, random

def lambda_handler(event, context):
    facts = [
        "AWS S3 was launched in 2006.",
        "Cloud computing can save up to 30% on IT costs.",
        "Netflix runs on AWS.",
        "AWS has more than 200 services.",
        "AWS Lambda sparked serverless adoption in 2014."
    ]
    
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"fact": random.choice(facts)})
    }
```

Click **Deploy** → **Test** with default event → See response.

---

## 3. Create API Gateway HTTP API

1. Open **API Gateway**
2. Click **Create API**
3. Select **HTTP API**
4. Integration → Choose your Lambda (`CloudFunFacts`)
5. Add route:

   * Method: **GET**
   * Path: **/funfact**
6. Create API

Copy your Invoke URL:

```
https://<api-id>.execute-api.<region>.amazonaws.com/funfact
```

Test in browser → Should display JSON fact.

---

# ⭐ Stage 2: Add DynamoDB for Dynamic Facts

## 1. Create DynamoDB Table

1. Open **DynamoDB**
2. Click **Create table**
3. Fill:

   * Table name: `CloudFacts`
   * Partition key: `FactID` (String)
4. Leave defaults → Create

---

## 2. Add Items

Go to **Explore table items** → **Create item**

Example:

```
FactID: "1"
FactText: "AWS S3 was launched in 2006."
```

Add 10–15 facts.

---

## 3. Give Lambda Permission to Read DynamoDB

1. Open **IAM**
2. Click **Roles**
3. Find your Lambda role (starts with `CloudFunFacts-role`)
4. Attach policy: **AmazonDynamoDBReadOnlyAccess**

---

## 4. Update Lambda with DynamoDB Logic

```python
import boto3, random, json

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("CloudFacts")

def lambda_handler(event, context):
    response = table.scan()
    items = response.get("Items", [])
    
    fact = random.choice(items)["FactText"]

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"fact": fact})
    }
```

Deploy → Test API → Should display DB facts.

---

# ⭐ Stage 3: Add Bedrock (Generative AI)

## 1. Enable Model Access

1. Open **Amazon Bedrock**
2. Go to **Model Catalog**
3. Search **Claude 3.5 Sonnet**
4. Click **Modify model access**
5. Enable access → Submit
6. Wait until status = **Access granted**

---

## 2. Add Bedrock Permission to Lambda

IAM → Lambda role → Attach:

* **AmazonBedrockFullAccess**

---

## 3. Update Lambda to Use Claude 3.5 Sonnet

```python
import boto3, json, random

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("CloudFacts")

bedrock = boto3.client("bedrock-runtime")

def lambda_handler(event, context):
    items = table.scan().get("Items", [])
    fact = random.choice(items)["FactText"]

    payload = {
        "anthropic_version": "bedrock-2023-05-31",
        "messages": [
            {
                "role": "user",
                "content": f"Rewrite this cloud fact in a fun, witty way: {fact}"
            }
        ],
        "max_tokens": 100,
        "temperature": 0.7
    }

    try:
        resp = bedrock.invoke_model(
            modelId="anthropic.claude-3-5-sonnet-20240620-v1:0",
            body=json.dumps(payload),
            accept="application/json",
            contentType="application/json"
        )

        data = json.loads(resp["body"].read())
        witty = data["content"][0]["text"].strip()

    except:
        witty = fact

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps({"fact": witty})
    }
```

Deploy → Test → Should return witty fact.

---

# ⭐ Stage 4: Build and Deploy Frontend with Amplify

## 1. Create `index.html`

Create a file named `index.html` and paste your frontend UI.

Replace API URL:

```js
const API_URL = "https://<api-id>.execute-api.<region>.amazonaws.com/funfact";
```

---

## 2. Deploy via AWS Amplify

1. Open **AWS Amplify Console**
2. Click **Host your web app**
3. Choose **Deploy without Git provider**
4. Upload a `.zip` containing:

   ```
   index.html
   ```
5. Deploy

Amplify gives you a public URL:

```
https://main.<hash>.amplifyapp.com
```

Test → Click button → Enjoy fun facts.

---

#  Clean Up Resources (Avoid Charges)

Delete these if not needed:

* Amplify App
* API Gateway API
* Lambda Function
* DynamoDB Table
* IAM role
* CloudWatch log groups

---

