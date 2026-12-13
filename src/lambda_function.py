import json
import os
import boto3

# Connect to DynamoDB
# Connect to DynamoDB only when required
dynamodb = None


def get_dynamodb():
    global dynamodb

    if dynamodb is None:
        dynamodb = boto3.resource(
            "dynamodb",
            region_name=os.environ.get("AWS_REGION", "ap-south-1")
        )

    return dynamodb

TABLE_NAME = os.environ.get("TABLE_NAME", "ResumeData")


def lambda_handler(event, context):
    """
    Serverless Resume API
    Retrieves resume information from DynamoDB.
    """

    path = event.get("path", "/")
    path = path.rstrip("/")

    allowed_sections = {
        "/personal": "personal",
        "/experience": "experience",
        "/education": "education",
        "/skills": "skills"
    }

    if path not in allowed_sections:
        return response(404, {
            "message": "Endpoint not found",
            "available_endpoints": list(allowed_sections.keys())
        })

    try:
        table = get_dynamodb().Table(TABLE_NAME)

        result = table.get_item(
            Key={
                "PK": "RESUME",
                "SK": allowed_sections[path]
            }
        )

        item = result.get("Item")

        if not item:
            return response(404, {
                "message": "Resume information not found"
            })

        return response(200, item.get("data", {}))

    except Exception as error:
        print(f"Error retrieving resume data: {error}")

        return response(500, {
            "message": "Internal server error"
        })


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(body, default=str)
    }