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


def test_is_palindrome():
    """
    Test the is_palindrome endpoint with various string inputs.
    """
    # Test palindrome (case-sensitive)
    response = client.get("/is-palindrome/racecar")
    assert response.status_code == 200
    assert response.json() == {"is_palindrome": True}
    
    # Test non-palindrome
    response = client.get("/is-palindrome/hello")
    assert response.status_code == 200
    assert response.json() == {"is_palindrome": False}
    
    # Test single character
    response = client.get("/is-palindrome/a")
    assert response.status_code == 200
    assert response.json() == {"is_palindrome": True}
    
    # Test empty string - the endpoint expects a path parameter, so we need to provide an empty string as the parameter value
    response = client.get("/is-palindrome/%20")  # URL-encoded space to represent empty string
    assert response.status_code == 200
    assert response.json() == {"is_palindrome": True}
    
    # Test palindrome with spaces (treated as regular characters)
    response = client.get("/is-palindrome/a%20man%20a%20plan%20a%20canal%20panama")
    assert response.status_code == 200
    # This should be False since spaces are included in comparison
    assert response.json() == {"is_palindrome": False}


def test_multiply():
    """
    Test the multiply endpoint with various integer inputs.
    """
    # Test positive numbers
    response = client.get("/multiply/6/7")
    assert response.status_code == 200
    assert response.json() == {"result": 42}
    
    # Test with zero
    response = client.get("/multiply/0/15")
    assert response.status_code == 200
    assert response.json() == {"result": 0}
    
    # Test negative numbers
    response = client.get("/multiply/-5/3")
    assert response.status_code == 200
    assert response.json() == {"result": -15}
    
    # Test two negative numbers
    response = client.get("/multiply/-4/-5")
    assert response.status_code == 200
    assert response.json() == {"result": 20}


def test_subtract():
    """
    Test the subtract endpoint with various integer inputs.
    """
    # Test positive numbers
    response = client.get("/subtract/10/4")
    assert response.status_code == 200
    assert response.json() == {"result": 6}
    
    # Test negative result
    response = client.get("/subtract/5/10")
    assert response.status_code == 200
    assert response.json() == {"result": -5}
    
    # Test with zero
    response = client.get("/subtract/0/7")
    assert response.status_code == 200
    assert response.json() == {"result": -7}
    
    # Test subtraction of zero
    response = client.get("/subtract/15/0")
    assert response.status_code == 200
    assert response.json() == {"result": 15}


def test_sqrt():
    """
    Test the sqrt endpoint with valid and invalid inputs.
    """
    response = client.get("/sqrt/16")
    assert response.status_code == 200
    assert response.json() == {"result": 4.0}
    
    response = client.get("/sqrt/-4")
    assert response.status_code == 400
    assert response.json() == {"detail": "Cannot take square root of a negative number"}


def test_square():
    """
    Test the square endpoint with positive and negative numbers.
    """
    response = client.get("/square/5")
    assert response.status_code == 200
    assert response.json() == {"result": 25}
    
    response = client.get("/square/-3")
    assert response.status_code == 200
    assert response.json() == {"result": 9}


def test_divide_valid():
    """
    Test the divide endpoint with valid inputs.
    """
    response = client.get("/divide/10/2")
    assert response.status_code == 200
    assert response.json() == {"result": 5.0}


def test_sqrt_negative_number():
    """
    Test the sqrt endpoint raises 400 error for negative input.
    """
    response = client.get("/sqrt/-4")
    assert response.status_code == 400
    assert response.json() == {"detail": "Cannot take square root of a negative number"}


def test_divide_by_zero():
    """
    Test the divide endpoint raises 400 error when denominator is zero.
    """
    response = client.get("/divide/10/0")
    assert response.status_code == 400
    assert response.json() == {"detail": "Cannot divide by zero"}


def test_add_positive_numbers():
    """
    Test the add endpoint with positive integers.
    """
    response = client.get("/add/5/3")
    assert response.status_code == 200
    assert response.json() == {"result": 8}


def test_current_date():
    """
    Test the current_date endpoint by sending a GET request to "/current-date"
    and checking the response contains today's date in ISO format.
    """
    response = client.get("/current-date")
    assert response.status_code == 200
    assert response.json() == {"date": date.today().isoformat()}
