import pytest
from fastapi.testclient import TestClient
from app import app
from datetime import date
from unittest.mock import patch

client = TestClient(app)


def test_root():
    """
    Test the root endpoint by sending a GET request to "/" and checking the response status code and JSON body.
    """
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the FastAPI application!"}

def test_days_until_new_year():
    # Mock date.today() to return a specific date for deterministic testing
    with patch("app.date") as mock_date:
        mock_date.today.return_value = date(2023, 12, 25) # Mock today's date
        # Ensure the date constructor still works when called from app.py
        mock_date.side_effect = lambda *args, **kwargs: date(*args, **kwargs)
        response = client.get("/days-until-new-year")
        assert response.status_code == 200
        assert response.json() == {"days_until_new_year": 7} # 2024-01-01 - 2023-12-25 = 7 days


def test_is_palindrome_false():
    response = client.get("/is-palindrome/hello")
    assert response.status_code == 200
    assert response.json() == {"is_palindrome": False}


def test_is_palindrome_true():
    response = client.get("/is-palindrome/madam")
    assert response.status_code == 200
    assert response.json() == {"is_palindrome": True}


def test_sqrt_endpoint():
    # Test square root of a positive number
    response = client.get("/sqrt/9")
    assert response.status_code == 200
    assert response.json() == {"result": 3.0}

    response = client.get("/sqrt/0")
    assert response.status_code == 200
    assert response.json() == {"result": 0.0}

    response = client.get("/sqrt/2.25")
    assert response.status_code == 200
    assert response.json() == {"result": 1.5}

    # Test square root of a negative number
    response = client.get("/sqrt/-4")
    assert response.status_code == 400
    assert response.json() == {"detail": "Cannot take square root of a negative number"}


def test_divide_endpoint():
    # Test successful division
    response = client.get("/divide/10/2")
    assert response.status_code == 200
    assert response.json() == {"result": 5.0}

    response = client.get("/divide/-10/2")
    assert response.status_code == 200
    assert response.json() == {"result": -5.0}

    response = client.get("/divide/0/5")
    assert response.status_code == 200
    assert response.json() == {"result": 0.0}

    # Test division by zero
    response = client.get("/divide/10/0")
    assert response.status_code == 400
    assert response.json() == {"detail": "Cannot divide by zero"}


def test_basic_math_operations():
    # Test /add
    response = client.get("/add/5/3")
    assert response.status_code == 200
    assert response.json() == {"result": 8}
    response = client.get("/add/-10/5")
    assert response.status_code == 200
    assert response.json() == {"result": -5}

    # Test /subtract
    response = client.get("/subtract/10/4")
    assert response.status_code == 200
    assert response.json() == {"result": 6}
    response = client.get("/subtract/5/10")
    assert response.status_code == 200
    assert response.json() == {"result": -5}

    # Test /multiply
    response = client.get("/multiply/6/7")
    assert response.status_code == 200
    assert response.json() == {"result": 42}
    response = client.get("/multiply/-2/5")
    assert response.status_code == 200
    assert response.json() == {"result": -10}

    # Test /square
    response = client.get("/square/4")
    assert response.status_code == 200
    assert response.json() == {"result": 16}
    response = client.get("/square/-3")
    assert response.status_code == 200
    assert response.json() == {"result": 9}
    response = client.get("/square/0")
    assert response.status_code == 200
    assert response.json() == {"result": 0}


def test_current_date_and_echo():
    # Test /current-date
    response = client.get("/current-date")
    assert response.status_code == 200
    assert response.json() == {"date": date.today().isoformat()}

    # Test /echo/{message}
    test_message = "hello_world"
    response = client.get(f"/echo/{test_message}")
    assert response.status_code == 200
    assert response.json() == {"message": test_message}

