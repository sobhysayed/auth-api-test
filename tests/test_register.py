import pytest
import requests
import json

REGISTER_URL = "http://127.0.0.1:8000/api/v1/auth/register"

HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}

with open("test_data/register_data.json") as f:
    test_data = json.load(f)


@pytest.mark.parametrize("payload", test_data, ids=[case["case"] for case in test_data])
def test_register(payload):
    expected_status = payload["expected_status"]
    assertions = payload.get("assert", {})
    case_name = payload["case"]

    request_body = {
        "name": payload["name"],
        "email": payload["email"],
        "password": payload["password"],
        "password_confirmation": payload["password_confirmation"]
    }

    response = requests.post(
        REGISTER_URL,
        json=request_body,
        headers=HEADERS
    )

    # Status code
    assert response.status_code == expected_status, (
        f"[{case_name}] Expected {expected_status}, "
        f"got {response.status_code}"
    )

    response_json = response.json()

    # Token existence
    if assertions.get("has_token"):
        assert "token" in response_json
        assert isinstance(response_json["token"], str)
        assert len(response_json["token"]) > 10

    # User existence
    if assertions.get("has_user"):
        assert "user" in response_json
        assert "email" in response_json["user"]
        assert isinstance(response_json["user"]["email"], str)

    # Validation errors
    if assertions.get("has_errors"):
        assert "errors" in response_json
