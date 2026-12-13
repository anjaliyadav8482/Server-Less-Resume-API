import json
import os
import boto3
from pathlib import Path


def load_resume_data():
    """Read resume information from the JSON file."""

    project_folder = Path(__file__).resolve().parent.parent
    json_file = project_folder / "data" / "resume.json"

    with open(json_file, "r", encoding="utf-8") as file:
        resume_data = json.load(file)

    return resume_data


def upload_to_dynamodb():
    """Upload resume sections to the DynamoDB table."""

    table_name = os.environ.get("TABLE_NAME", "ResumeData")
    region = os.environ.get("AWS_REGION", "ap-south-1")

    dynamodb = boto3.resource(
        "dynamodb",
        region_name=region
    )

    table = dynamodb.Table(table_name)
    resume_data = load_resume_data()

    for section, data in resume_data.items():
        table.put_item(
            Item={
                "PK": "RESUME",
                "SK": section,
                "data": data
            }
        )

    print("Resume data uploaded successfully!")


if __name__ == "__main__":
    upload_to_dynamodb()