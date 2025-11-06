"""
End-to-End Tests for FastAPI Calculator

This module contains end-to-end tests using Playwright to simulate real user
interactions with the calculator API through browser automation and API calls.
"""
import pytest
from playwright.async_api import async_playwright, Browser, Page
import asyncio
import uvicorn
import threading
import time
import requests
from contextlib import asynccontextmanager


class TestServer:
    """Test server management for E2E tests"""
    
    def __init__(self, host="127.0.0.1", port=8001):
        self.host = host
        self.port = port
        self.server = None
        self.server_thread = None
        self.base_url = f"http://{host}:{port}"
    
    def start_server(self):
        """Start the FastAPI server in a separate thread"""
        def run_server():
            from main import app
            config = uvicorn.Config(app, host=self.host, port=self.port, log_level="error")
            server = uvicorn.Server(config)
            asyncio.run(server.serve())
        
        self.server_thread = threading.Thread(target=run_server, daemon=True)
        self.server_thread.start()
        
        # Wait for server to start
        for _ in range(30):  # Wait up to 30 seconds
            try:
                response = requests.get(f"{self.base_url}/health", timeout=1)
                if response.status_code == 200:
                    return True
            except requests.exceptions.RequestException:
                time.sleep(1)
        
        raise RuntimeError("Server failed to start")
    
    def stop_server(self):
        """Stop the server (server will stop when main thread exits)"""
        pass


@pytest.fixture(scope="session")
def test_server():
    """Fixture to provide a running test server"""
    server = TestServer()
    server.start_server()
    yield server
    server.stop_server()


@pytest.fixture
async def browser():
    """Fixture to provide a Playwright browser instance"""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        yield browser
        await browser.close()


@pytest.fixture
async def page(browser: Browser):
    """Fixture to provide a browser page"""
    page = await browser.new_page()
    yield page
    await page.close()


class TestHomePage:
    """Test cases for the home page UI"""
    
    @pytest.mark.asyncio
    async def test_home_page_loads(self, page: Page, test_server: TestServer):
        """Test that home page loads correctly"""
        await page.goto(test_server.base_url)
        
        # Check page title
        title = await page.title()
        assert "FastAPI Calculator" in title
        
        # Check main heading
        heading = await page.locator("h1").text_content()
        assert "FastAPI Calculator" in heading
    
    @pytest.mark.asyncio
    async def test_home_page_contains_endpoints(self, page: Page, test_server: TestServer):
        """Test that home page shows available endpoints"""
        await page.goto(test_server.base_url)
        
        # Check that endpoint information is displayed
        content = await page.content()
        assert "/add" in content
        assert "/subtract" in content
        assert "/multiply" in content
        assert "/divide" in content
        assert "/power" in content
        assert "/sqrt" in content
    
    @pytest.mark.asyncio
    async def test_documentation_links(self, page: Page, test_server: TestServer):
        """Test that documentation links are present and working"""
        await page.goto(test_server.base_url)
        
        # Check for documentation links
        docs_link = page.locator('a[href="/docs"]')
        assert await docs_link.count() > 0
        
        redoc_link = page.locator('a[href="/redoc"]')
        assert await redoc_link.count() > 0
        
        # Test docs link navigation
        await docs_link.click()
        await page.wait_for_url("**/docs")
        
        # Check that Swagger UI loaded
        swagger_title = await page.title()
        assert "FastAPI" in swagger_title or "Swagger" in swagger_title


class TestAPIDocumentation:
    """Test cases for API documentation pages"""
    
    @pytest.mark.asyncio
    async def test_swagger_ui_loads(self, page: Page, test_server: TestServer):
        """Test that Swagger UI documentation loads"""
        await page.goto(f"{test_server.base_url}/docs")
        
        # Wait for Swagger UI to load
        await page.wait_for_selector(".swagger-ui", timeout=10000)
        
        # Check that API endpoints are listed
        content = await page.content()
        assert "/add" in content
        assert "/subtract" in content
        assert "/multiply" in content
        assert "/divide" in content
    
    @pytest.mark.asyncio
    async def test_redoc_loads(self, page: Page, test_server: TestServer):
        """Test that ReDoc documentation loads"""
        await page.goto(f"{test_server.base_url}/redoc")
        
        # Wait for ReDoc to load
        await page.wait_for_selector("[data-section-id]", timeout=10000)
        
        # Check that API information is displayed
        content = await page.content()
        assert "FastAPI Calculator" in content


class TestAPIEndpointsE2E:
    """End-to-end tests for API endpoints using HTTP requests"""
    
    def test_addition_endpoint_e2e(self, test_server: TestServer):
        """Test addition endpoint end-to-end"""
        response = requests.post(
            f"{test_server.base_url}/add",
            json={"a": 10, "b": 5},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 15
        assert data["operation"] == "addition"
    
    def test_subtraction_endpoint_e2e(self, test_server: TestServer):
        """Test subtraction endpoint end-to-end"""
        response = requests.post(
            f"{test_server.base_url}/subtract",
            json={"a": 10, "b": 3},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 7
        assert data["operation"] == "subtraction"
    
    def test_multiplication_endpoint_e2e(self, test_server: TestServer):
        """Test multiplication endpoint end-to-end"""
        response = requests.post(
            f"{test_server.base_url}/multiply",
            json={"a": 6, "b": 7},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 42
        assert data["operation"] == "multiplication"
    
    def test_division_endpoint_e2e(self, test_server: TestServer):
        """Test division endpoint end-to-end"""
        response = requests.post(
            f"{test_server.base_url}/divide",
            json={"a": 20, "b": 4},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 5
        assert data["operation"] == "division"
    
    def test_division_by_zero_e2e(self, test_server: TestServer):
        """Test division by zero error end-to-end"""
        response = requests.post(
            f"{test_server.base_url}/divide",
            json={"a": 10, "b": 0},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 400
        data = response.json()
        assert "Division by zero is not allowed" in data["detail"]
    
    def test_power_endpoint_e2e(self, test_server: TestServer):
        """Test exponentiation endpoint end-to-end"""
        response = requests.post(
            f"{test_server.base_url}/power",
            json={"a": 3, "b": 4},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 81
        assert data["operation"] == "exponentiation"
    
    def test_square_root_endpoint_e2e(self, test_server: TestServer):
        """Test square root endpoint end-to-end"""
        response = requests.post(
            f"{test_server.base_url}/sqrt",
            json={"number": 25},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["result"] == 5
        assert data["operation"] == "square_root"
    
    def test_square_root_negative_e2e(self, test_server: TestServer):
        """Test square root of negative number error end-to-end"""
        response = requests.post(
            f"{test_server.base_url}/sqrt",
            json={"number": -9},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 400
        data = response.json()
        assert "Cannot calculate square root of negative number" in data["detail"]
    
    def test_health_check_e2e(self, test_server: TestServer):
        """Test health check endpoint end-to-end"""
        response = requests.get(f"{test_server.base_url}/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "FastAPI Calculator"


class TestComplexCalculationScenarios:
    """Test complex calculation scenarios end-to-end"""
    
    def test_chained_calculations(self, test_server: TestServer):
        """Test performing chained calculations"""
        base_url = test_server.base_url
        
        # Step 1: Add 5 + 3 = 8
        response1 = requests.post(f"{base_url}/add", json={"a": 5, "b": 3})
        assert response1.status_code == 200
        result1 = response1.json()["result"]
        assert result1 == 8
        
        # Step 2: Multiply result by 2 = 16
        response2 = requests.post(f"{base_url}/multiply", json={"a": result1, "b": 2})
        assert response2.status_code == 200
        result2 = response2.json()["result"]
        assert result2 == 16
        
        # Step 3: Take square root = 4
        response3 = requests.post(f"{base_url}/sqrt", json={"number": result2})
        assert response3.status_code == 200
        result3 = response3.json()["result"]
        assert result3 == 4
        
        # Step 4: Raise to power of 3 = 64
        response4 = requests.post(f"{base_url}/power", json={"a": result3, "b": 3})
        assert response4.status_code == 200
        result4 = response4.json()["result"]
        assert result4 == 64
    
    def test_decimal_precision_calculations(self, test_server: TestServer):
        """Test calculations with decimal precision"""
        base_url = test_server.base_url
        
        # Test decimal addition
        response = requests.post(f"{base_url}/add", json={"a": 0.1, "b": 0.2})
        assert response.status_code == 200
        result = response.json()["result"]
        assert abs(result - 0.3) < 1e-10  # Account for floating point precision
        
        # Test decimal division
        response = requests.post(f"{base_url}/divide", json={"a": 1, "b": 3})
        assert response.status_code == 200
        result = response.json()["result"]
        assert abs(result - 0.3333333333333333) < 1e-10
    
    def test_large_number_calculations(self, test_server: TestServer):
        """Test calculations with large numbers"""
        base_url = test_server.base_url
        
        # Test large number addition
        large_num = 1e12
        response = requests.post(f"{base_url}/add", json={"a": large_num, "b": large_num})
        assert response.status_code == 200
        result = response.json()["result"]
        assert result == 2e12
        
        # Test large number multiplication
        response = requests.post(f"{base_url}/multiply", json={"a": 1e6, "b": 1e6})
        assert response.status_code == 200
        result = response.json()["result"]
        assert result == 1e12


class TestErrorHandlingE2E:
    """Test error handling scenarios end-to-end"""
    
    def test_invalid_json_input(self, test_server: TestServer):
        """Test handling of invalid JSON input"""
        response = requests.post(
            f"{test_server.base_url}/add",
            data="invalid json",
            headers={"Content-Type": "application/json"}
        )
        assert response.status_code == 422
    
    def test_missing_fields(self, test_server: TestServer):
        """Test handling of missing required fields"""
        response = requests.post(
            f"{test_server.base_url}/add",
            json={"a": 5},  # Missing 'b' field
            headers={"Content-Type": "application/json"}
        )
        assert response.status_code == 422
    
    def test_wrong_data_types(self, test_server: TestServer):
        """Test handling of wrong data types"""
        response = requests.post(
            f"{test_server.base_url}/add",
            json={"a": "five", "b": "three"},
            headers={"Content-Type": "application/json"}
        )
        assert response.status_code == 422
    
    def test_nonexistent_endpoint(self, test_server: TestServer):
        """Test accessing nonexistent endpoint"""
        response = requests.post(
            f"{test_server.base_url}/nonexistent",
            json={"a": 1, "b": 2}
        )
        assert response.status_code == 404


class TestPerformanceE2E:
    """Test performance scenarios end-to-end"""
    
    def test_concurrent_requests(self, test_server: TestServer):
        """Test handling multiple concurrent requests"""
        import concurrent.futures
        
        def make_request(i):
            return requests.post(
                f"{test_server.base_url}/add",
                json={"a": i, "b": i + 1}
            )
        
        # Make 20 concurrent requests
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_request, i) for i in range(20)]
            
            # Check all requests succeeded
            for i, future in enumerate(futures):
                response = future.result()
                assert response.status_code == 200
                assert response.json()["result"] == i + (i + 1)
    
    def test_response_time(self, test_server: TestServer):
        """Test that API responses are reasonably fast"""
        import time
        
        start_time = time.time()
        response = requests.post(
            f"{test_server.base_url}/add",
            json={"a": 1, "b": 2}
        )
        end_time = time.time()
        
        assert response.status_code == 200
        response_time = end_time - start_time
        assert response_time < 1.0  # Should respond within 1 second


if __name__ == "__main__":
    pytest.main([__file__, "-v"])