"""
Integration tests for FastAPI Calculator endpoints

This module contains comprehensive integration tests for all API endpoints
using FastAPI's TestClient and pytest.
"""
import pytest
from fastapi.testclient import TestClient
from main import app
import json


# Create test client
client = TestClient(app)


class TestHealthEndpoint:
    """Test cases for health check endpoint"""
    
    def test_health_check(self):
        """Test health check endpoint returns correct status"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy", "service": "FastAPI Calculator"}


class TestHomeEndpoint:
    """Test cases for home page endpoint"""
    
    def test_home_page(self):
        """Test home page returns HTML content"""
        response = client.get("/")
        assert response.status_code == 200
        assert response.headers["content-type"] == "text/html; charset=utf-8"
        assert "FastAPI Calculator" in response.text
        assert "/docs" in response.text
        assert "/redoc" in response.text


class TestAdditionEndpoint:
    """Test cases for addition endpoint"""
    
    def test_add_positive_numbers(self):
        """Test addition with positive numbers"""
        response = client.post(
            "/add",
            json={"a": 5, "b": 3}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 8
        assert data["operation"] == "addition"
        assert data["operands"] == {"a": 5, "b": 3}
    
    def test_add_negative_numbers(self):
        """Test addition with negative numbers"""
        response = client.post(
            "/add",
            json={"a": -5, "b": -3}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == -8
        assert data["operation"] == "addition"
    
    def test_add_decimal_numbers(self):
        """Test addition with decimal numbers"""
        response = client.post(
            "/add",
            json={"a": 2.5, "b": 3.7}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == pytest.approx(6.2)
    
    def test_add_zero(self):
        """Test addition with zero"""
        response = client.post(
            "/add",
            json={"a": 10, "b": 0}
        )
        assert response.status_code == 200
        assert response.json()["result"] == 10
    
    def test_add_invalid_input_missing_field(self):
        """Test addition with missing field"""
        response = client.post(
            "/add",
            json={"a": 5}  # Missing 'b' field
        )
        assert response.status_code == 422  # Unprocessable Entity
    
    def test_add_invalid_input_wrong_type(self):
        """Test addition with wrong data type"""
        response = client.post(
            "/add",
            json={"a": "five", "b": 3}  # 'a' should be a number
        )
        assert response.status_code == 422


class TestSubtractionEndpoint:
    """Test cases for subtraction endpoint"""
    
    def test_subtract_positive_numbers(self):
        """Test subtraction with positive numbers"""
        response = client.post(
            "/subtract",
            json={"a": 10, "b": 3}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 7
        assert data["operation"] == "subtraction"
        assert data["operands"] == {"a": 10, "b": 3}
    
    def test_subtract_negative_result(self):
        """Test subtraction resulting in negative number"""
        response = client.post(
            "/subtract",
            json={"a": 3, "b": 10}
        )
        assert response.status_code == 200
        assert response.json()["result"] == -7
    
    def test_subtract_negative_numbers(self):
        """Test subtraction with negative numbers"""
        response = client.post(
            "/subtract",
            json={"a": -5, "b": -3}
        )
        assert response.status_code == 200
        assert response.json()["result"] == -2
    
    def test_subtract_decimal_numbers(self):
        """Test subtraction with decimal numbers"""
        response = client.post(
            "/subtract",
            json={"a": 10.5, "b": 3.2}
        )
        assert response.status_code == 200
        assert response.json()["result"] == pytest.approx(7.3)


class TestMultiplicationEndpoint:
    """Test cases for multiplication endpoint"""
    
    def test_multiply_positive_numbers(self):
        """Test multiplication with positive numbers"""
        response = client.post(
            "/multiply",
            json={"a": 4, "b": 5}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 20
        assert data["operation"] == "multiplication"
        assert data["operands"] == {"a": 4, "b": 5}
    
    def test_multiply_by_zero(self):
        """Test multiplication by zero"""
        response = client.post(
            "/multiply",
            json={"a": 10, "b": 0}
        )
        assert response.status_code == 200
        assert response.json()["result"] == 0
    
    def test_multiply_negative_numbers(self):
        """Test multiplication with negative numbers"""
        response = client.post(
            "/multiply",
            json={"a": -3, "b": 4}
        )
        assert response.status_code == 200
        assert response.json()["result"] == -12
    
    def test_multiply_decimal_numbers(self):
        """Test multiplication with decimal numbers"""
        response = client.post(
            "/multiply",
            json={"a": 2.5, "b": 4.0}
        )
        assert response.status_code == 200
        assert response.json()["result"] == 10.0


class TestDivisionEndpoint:
    """Test cases for division endpoint"""
    
    def test_divide_positive_numbers(self):
        """Test division with positive numbers"""
        response = client.post(
            "/divide",
            json={"a": 15, "b": 3}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 5
        assert data["operation"] == "division"
        assert data["operands"] == {"a": 15, "b": 3}
    
    def test_divide_with_decimal_result(self):
        """Test division resulting in decimal"""
        response = client.post(
            "/divide",
            json={"a": 10, "b": 4}
        )
        assert response.status_code == 200
        assert response.json()["result"] == 2.5
    
    def test_divide_negative_numbers(self):
        """Test division with negative numbers"""
        response = client.post(
            "/divide",
            json={"a": -10, "b": 2}
        )
        assert response.status_code == 200
        assert response.json()["result"] == -5
    
    def test_divide_by_zero_error(self):
        """Test division by zero returns error"""
        response = client.post(
            "/divide",
            json={"a": 10, "b": 0}
        )
        assert response.status_code == 400
        assert "Division by zero is not allowed" in response.json()["detail"]
    
    def test_divide_zero_by_number(self):
        """Test dividing zero by a number"""
        response = client.post(
            "/divide",
            json={"a": 0, "b": 5}
        )
        assert response.status_code == 200
        assert response.json()["result"] == 0


class TestPowerEndpoint:
    """Test cases for exponentiation endpoint"""
    
    def test_power_positive_numbers(self):
        """Test exponentiation with positive numbers"""
        response = client.post(
            "/power",
            json={"a": 2, "b": 3}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 8
        assert data["operation"] == "exponentiation"
        assert data["operands"] == {"a": 2, "b": 3}
    
    def test_power_zero_exponent(self):
        """Test any number to the power of zero"""
        response = client.post(
            "/power",
            json={"a": 5, "b": 0}
        )
        assert response.status_code == 200
        assert response.json()["result"] == 1
    
    def test_power_negative_exponent(self):
        """Test negative exponent"""
        response = client.post(
            "/power",
            json={"a": 2, "b": -2}
        )
        assert response.status_code == 200
        assert response.json()["result"] == 0.25
    
    def test_power_fractional_exponent(self):
        """Test fractional exponent (square root)"""
        response = client.post(
            "/power",
            json={"a": 4, "b": 0.5}
        )
        assert response.status_code == 200
        assert response.json()["result"] == pytest.approx(2.0)
    
    def test_power_negative_base(self):
        """Test negative base"""
        response = client.post(
            "/power",
            json={"a": -2, "b": 3}
        )
        assert response.status_code == 200
        assert response.json()["result"] == -8
    
    def test_power_overflow_error(self):
        """Test overflow error with very large result"""
        response = client.post(
            "/power",
            json={"a": 10, "b": 400}
        )
        assert response.status_code == 400
        assert "Result is too large to compute" in response.json()["detail"]


class TestSquareRootEndpoint:
    """Test cases for square root endpoint"""
    
    def test_sqrt_perfect_square(self):
        """Test square root of perfect squares"""
        response = client.post(
            "/sqrt",
            json={"number": 16}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 4
        assert data["operation"] == "square_root"
        assert data["operand"] == 16
    
    def test_sqrt_non_perfect_square(self):
        """Test square root of non-perfect squares"""
        response = client.post(
            "/sqrt",
            json={"number": 2}
        )
        assert response.status_code == 200
        assert response.json()["result"] == pytest.approx(1.4142135623730951)
    
    def test_sqrt_zero(self):
        """Test square root of zero"""
        response = client.post(
            "/sqrt",
            json={"number": 0}
        )
        assert response.status_code == 200
        assert response.json()["result"] == 0
    
    def test_sqrt_decimal_number(self):
        """Test square root of decimal number"""
        response = client.post(
            "/sqrt",
            json={"number": 0.25}
        )
        assert response.status_code == 200
        assert response.json()["result"] == 0.5
    
    def test_sqrt_negative_number_error(self):
        """Test square root of negative number returns error"""
        response = client.post(
            "/sqrt",
            json={"number": -4}
        )
        assert response.status_code == 400
        assert "Cannot calculate square root of negative number" in response.json()["detail"]
    
    def test_sqrt_invalid_input_missing_field(self):
        """Test square root with missing field"""
        response = client.post(
            "/sqrt",
            json={}  # Missing 'number' field
        )
        assert response.status_code == 422


class TestAPIResponseFormat:
    """Test cases for API response format consistency"""
    
    def test_calculation_response_structure(self):
        """Test that calculation responses have consistent structure"""
        response = client.post("/add", json={"a": 1, "b": 2})
        data = response.json()
        
        # Check required fields
        assert "result" in data
        assert "operation" in data
        assert "operands" in data
        
        # Check data types
        assert isinstance(data["result"], (int, float))
        assert isinstance(data["operation"], str)
        assert isinstance(data["operands"], dict)
    
    def test_single_number_response_structure(self):
        """Test that single number responses have consistent structure"""
        response = client.post("/sqrt", json={"number": 4})
        data = response.json()
        
        # Check required fields
        assert "result" in data
        assert "operation" in data
        assert "operand" in data
        
        # Check data types
        assert isinstance(data["result"], (int, float))
        assert isinstance(data["operation"], str)
        assert isinstance(data["operand"], (int, float))
    
    def test_error_response_structure(self):
        """Test that error responses have consistent structure"""
        response = client.post("/divide", json={"a": 1, "b": 0})
        
        assert response.status_code == 400
        error_data = response.json()
        assert "detail" in error_data


class TestConcurrentRequests:
    """Test cases for handling concurrent requests"""
    
    def test_multiple_simultaneous_calculations(self):
        """Test handling multiple simultaneous calculations"""
        import concurrent.futures
        import threading
        
        def make_request(a, b):
            return client.post("/add", json={"a": a, "b": b})
        
        # Make multiple concurrent requests
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
            futures = []
            for i in range(10):
                future = executor.submit(make_request, i, i+1)
                futures.append(future)
            
            # Check all requests succeeded
            for i, future in enumerate(futures):
                response = future.result()
                assert response.status_code == 200
                assert response.json()["result"] == i + (i + 1)


class TestInputValidation:
    """Test cases for input validation"""
    
    def test_extremely_large_numbers(self):
        """Test handling extremely large numbers"""
        large_num = 1e100
        response = client.post("/add", json={"a": large_num, "b": large_num})
        assert response.status_code == 200
        assert response.json()["result"] == 2e100
    
    def test_extremely_small_numbers(self):
        """Test handling extremely small numbers"""
        small_num = 1e-100
        response = client.post("/add", json={"a": small_num, "b": small_num})
        assert response.status_code == 200
        assert response.json()["result"] == pytest.approx(2e-100)
    
    def test_large_positive_numbers(self):
        """Test handling very large positive numbers"""
        large_num = 1e50
        response = client.post("/add", json={"a": large_num, "b": large_num})
        assert response.status_code == 200
        assert response.json()["result"] == 2e50
    
    def test_large_negative_numbers(self):
        """Test handling very large negative numbers"""
        large_neg = -1e50
        response = client.post("/add", json={"a": large_neg, "b": large_neg})
        assert response.status_code == 200
        assert response.json()["result"] == -2e50


if __name__ == "__main__":
    pytest.main([__file__])