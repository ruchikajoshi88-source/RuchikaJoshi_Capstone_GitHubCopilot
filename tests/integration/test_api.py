import pytest
from fastapi.testclient import TestClient

from apps.unit_converter.main import app


client = TestClient(app)


@pytest.mark.parametrize(
    ("value", "operation", "expected"),
    [
        ("0", "C_TO_F", 32.0),
        ("100", "C_TO_F", 212.0),
        ("-40", "F_TO_C", -40.0),
        ("10", "KM_TO_MI", 6.21),
        ("10", "KG_TO_LB", 22.05),
        ("0.5", "C_TO_F", 32.9),
        ("1.5", "KM_TO_MI", 0.93),
        ("1.5", "KG_TO_LB", 3.31),
    ],
)
def test_convert_endpoint_returns_result(value, operation, expected):
    response = client.post(
        "/api/convert",
        json={"value": value, "operation": operation},
    )

    assert response.status_code == 200
    assert response.json() == {
        "input_value": value,
        "operation": operation,
        "result": expected,
    }


@pytest.mark.parametrize("value", ["", " ", "abc", "NaN", "Infinity", "1e1000"])
def test_convert_endpoint_returns_clear_error_for_invalid_value(value):
    response = client.post(
        "/api/convert",
        json={"value": value, "operation": "C_TO_F"},
    )

    assert response.status_code == 422
    assert isinstance(response.json()["detail"], str)
    assert response.json()["detail"]


def test_convert_endpoint_rejects_unsupported_operation():
    response = client.post(
        "/api/convert",
        json={"value": "10", "operation": "YARDS_TO_METERS"},
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Select a supported conversion."


@pytest.mark.parametrize("value", ["31.996", "32.004"])
def test_convert_endpoint_returns_positive_zero_for_rounded_zero(value):
    response = client.post(
        "/api/convert",
        json={"value": value, "operation": "F_TO_C"},
    )

    assert response.status_code == 200
    assert str(response.json()["result"]) == "0.0"


def test_convert_endpoint_rejects_result_outside_json_numeric_precision():
    response = client.post(
        "/api/convert",
        json={"value": "9007199254740993", "operation": "C_TO_F"},
    )

    assert response.status_code == 422
    assert response.json()["detail"] == (
        "Result is outside the supported numeric precision."
    )


def test_convert_endpoint_rejects_non_string_value():
    response = client.post(
        "/api/convert",
        json={"value": 10, "operation": "C_TO_F"},
    )

    assert response.status_code == 422
    assert response.json()["detail"]


def test_home_page_is_served():
    response = client.get("/")

    assert response.status_code == 200
    assert "Unit Converter" in response.text


@pytest.mark.parametrize(
    ("path", "expected_content_type"),
    [
        ("/static/styles.css", "text/css"),
        ("/static/app.js", "javascript"),
    ],
)
def test_static_assets_are_served(path, expected_content_type):
    response = client.get(path)

    assert response.status_code == 200
    assert expected_content_type in response.headers["content-type"]
