import pytest
import requests
import json

LOGIN_URL = "http://127.0.0.1:8000/api/v1/auth/login"

HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}

# Load test data
with open("test_data/login_data.json") as f:
    test_data = json.load(f)


@pytest.mark.parametrize("payload", test_data)
def test_login(payload):
    """Login API tests"""
    expected_status = payload["expected_status"]
    assertions = payload.get("assert", {})
    case_name = payload.get("case")
    response = requests.post(
        LOGIN_URL,
        json={
            "email": payload["email"],
            "password": payload["password"]
        },
        headers=HEADERS
    )

    # Status code validation
    assert response.status_code == expected_status, (
        f"[{case_name}] Expected {expected_status}, "
        f"got {response.status_code}"
    )

    response_json = response.json()

    # Message assertion
    if "message_contains" in assertions:
        assert "message" in response_json
        assert assertions["message_contains"] in response_json["message"]

    # Token existence
    if assertions.get("has_token"):
        assert isinstance(response_json["token"], str)
        assert len(response_json["token"]) > 10

    # User object validation
    if assertions.get("has_user"):
        assert "user" in response_json
        assert "email" in response_json["user"]
        assert isinstance(response_json["user"]["email"], str)

    # Errors existence
    if assertions.get("has_errors"):
        assert "errors" in response_json
