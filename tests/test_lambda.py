import json
from src.load_resume_data import load_resume_data
from src.lambda_function import response, lambda_handler


def test_response_format():
    result = response(200, {"message": "Success"})

    assert result["statusCode"] == 200
    assert json.loads(result["body"]) == {"message": "Success"}


def test_invalid_endpoint():
    event = {"path": "/invalid"}

    result = lambda_handler(event, None)

    assert result["statusCode"] == 404

    body = json.loads(result["body"])
    assert body["message"] == "Endpoint not found"
    from src.load_resume_data import load_resume_data


def test_load_resume_data():
    data = load_resume_data()

    assert "personal" in data
    assert "experience" in data
    assert "education" in data
    assert "skills" in data