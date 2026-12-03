
import boto3
import json

lambda_client = boto3.client(
    "lambda",
    region_name="eu-north-1"
)

request = {
    "url": "http://bit.ly/mlbookcamp-pants"
}

response = lambda_client.invoke(
    FunctionName="clothing-classification-lambda",
    InvocationType="RequestResponse",
    Payload=json.dumps(request)
)

result = json.loads(response["Payload"].read())

print(json.dumps(result, indent=2))
