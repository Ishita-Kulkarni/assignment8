# FastAPI Calculator

A comprehensive calculator API built with FastAPI, featuring complete test coverage including unit tests, integration tests, and end-to-end tests.

## 🚀 Features

- **RESTful API** with FastAPI
- **Mathematical Operations**: Addition, Subtraction, Multiplication, Division, Power, Square Root
- **Comprehensive Testing**: Unit, Integration, and E2E tests
- **Interactive Documentation**: Swagger UI and ReDoc
- **Error Handling**: Proper validation and error responses
- **Type Safety**: Pydantic models for request/response validation

## 📁 Project Structure

```
fastapi_calc/
├── main.py              # FastAPI application with API endpoints
├── models.py            # Pydantic models for request/response validation
├── operations.py        # Core calculator functions (separated for unit testing)
├── requirements.txt     # Project dependencies
├── pyproject.toml      # PyTest configuration
├── start_server.sh     # Server startup script
├── run_tests.sh        # Test runner script
├── test_operations.py  # Unit tests for calculator operations
├── test_main.py        # Integration tests for FastAPI endpoints
├── test_e2e.py         # End-to-end tests with Playwright
└── venv/               # Python virtual environment
```

## 🛠️ Setup and Installation

### Prerequisites
- Python 3.12+
- pip (Python package manager)

### Installation Steps

1. **Clone/Navigate to the project directory:**
   ```bash
   cd /home/ishit/fastapi_calc
   ```

2. **Create and activate virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers (for E2E tests):**
   ```bash
   playwright install chromium
   ```

## 🏃‍♂️ Running the Application

### Start the Server

**Option 1: Using the startup script**
```bash
./start_server.sh
```

**Option 2: Using uvicorn directly**
```bash
source venv/bin/activate
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

The server will start at: `http://localhost:8000`

### API Documentation

Once the server is running, access the interactive documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Home Page**: http://localhost:8000

## 📡 API Endpoints

### Calculator Operations

| Endpoint | Method | Description | Request Body |
|----------|--------|-------------|--------------|
| `/add` | POST | Add two numbers | `{"a": float, "b": float}` |
| `/subtract` | POST | Subtract b from a | `{"a": float, "b": float}` |
| `/multiply` | POST | Multiply two numbers | `{"a": float, "b": float}` |
| `/divide` | POST | Divide a by b | `{"a": float, "b": float}` |
| `/power` | POST | Raise a to power of b | `{"a": float, "b": float}` |
| `/sqrt` | POST | Square root of number | `{"number": float}` |

### Utility Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Home page with API info |
| `/health` | GET | Health check endpoint |

### Example Usage

```bash
# Addition
curl -X POST "http://localhost:8000/add" \
     -H "Content-Type: application/json" \
     -d '{"a": 5, "b": 3}'

# Response: {"result": 8, "operation": "addition", "operands": {"a": 5, "b": 3}}

# Square root
curl -X POST "http://localhost:8000/sqrt" \
     -H "Content-Type: application/json" \
     -d '{"number": 16}'

# Response: {"result": 4, "operation": "square_root", "operand": 16}
```

## 🧪 Testing

This project includes comprehensive testing at three levels:

### Test Types

1. **Unit Tests** (`test_operations.py`)
   - Test individual calculator functions
   - 45 test cases covering all mathematical operations
   - Edge cases, error conditions, and boundary values

2. **Integration Tests** (`test_main.py`)
   - Test FastAPI endpoints using TestClient
   - 41 test cases covering all API endpoints
   - Request/response validation, error handling, concurrent requests

3. **End-to-End Tests** (`test_e2e.py`)
   - Real HTTP requests to running server
   - Browser automation with Playwright
   - Complete user journey testing

### Running Tests

**Using the test runner script (recommended):**

```bash
# Run all tests
./run_tests.sh

# Run specific test types
./run_tests.sh unit           # Unit tests only
./run_tests.sh integration    # Integration tests only
./run_tests.sh e2e           # E2E API tests only
./run_tests.sh coverage      # All tests with coverage report

# Get help
./run_tests.sh help
```

**Using pytest directly:**

```bash
source venv/bin/activate

# Run all tests
python -m pytest test_operations.py test_main.py -v

# Run with coverage
python -m pytest --cov=. --cov-report=html --cov-report=term-missing

# Run specific test file
python -m pytest test_operations.py -v

# Run specific test class
python -m pytest test_main.py::TestAdditionEndpoint -v

# Run E2E tests
python -m pytest test_e2e.py::TestAPIEndpointsE2E -v
```

### Test Coverage

The tests achieve **99% code coverage** across all modules:

- **operations.py**: 98% coverage (40/40 statements, 1 unreachable branch)
- **main.py**: 100% coverage (44/44 statements)
- **models.py**: 100% coverage (18/18 statements)

Coverage reports are generated in:
- **HTML Report**: `htmlcov/index.html`
- **XML Report**: `coverage.xml`
- **Terminal Report**: Displayed after running tests

### Test Configuration

Tests are configured in `pyproject.toml` with:

- **Automatic test discovery**
- **Coverage reporting**
- **HTML test reports** (generated in `reports/report.html`)
- **Async test support**
- **Custom markers** for test categorization

## 🔧 Dependencies

### Runtime Dependencies
- **FastAPI**: Web framework for building APIs
- **Uvicorn**: ASGI server for running FastAPI applications
- **Pydantic**: Data validation and settings management

### Testing Dependencies
- **pytest**: Testing framework
- **pytest-asyncio**: Async test support
- **httpx**: HTTP client for testing FastAPI applications
- **playwright**: Browser automation for E2E tests
- **pytest-html**: HTML test reports
- **pytest-cov**: Test coverage reporting
- **requests**: HTTP library for E2E API tests

## 🏗️ Architecture

### Code Organization

- **Separation of Concerns**: Business logic separated from API layer
- **operations.py**: Pure functions for mathematical operations
- **main.py**: FastAPI application with endpoint definitions
- **models.py**: Pydantic models for type safety and validation

### Error Handling

- **Custom Exceptions**: `CalculatorError` for domain-specific errors
- **HTTP Status Codes**: Proper 400/422 responses for client errors
- **Validation**: Automatic request validation with Pydantic

### Testing Strategy

- **Test Pyramid**: More unit tests, fewer integration tests, minimal E2E tests
- **Isolated Testing**: Each test is independent and can run in isolation
- **Comprehensive Coverage**: All code paths, edge cases, and error conditions tested

## 🚀 Development

### Adding New Operations

1. **Add function to `operations.py`**:
   ```python
   def new_operation(a: float, b: float) -> float:
       \"\"\"New mathematical operation\"\"\"
       return a + b  # Your implementation
   ```

2. **Add endpoint to `main.py`**:
   ```python
   @app.post("/new-operation", response_model=CalculationResponse)
   async def new_operation_endpoint(request: CalculationRequest):
       result = operations.new_operation(request.a, request.b)
       return CalculationResponse(...)
   ```

3. **Add tests**:
   - Unit tests in `test_operations.py`
   - Integration tests in `test_main.py`
   - E2E tests in `test_e2e.py`

### Running in Development Mode

```bash
# Start server with auto-reload
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# Run tests in watch mode (requires pytest-watch)
ptw -- test_operations.py test_main.py
```

## 📈 Performance

The API is designed for high performance:

- **Async Support**: FastAPI's async capabilities for concurrent requests
- **Input Validation**: Fast Pydantic validation
- **Lightweight Operations**: Pure mathematical functions with minimal overhead
- **Tested Concurrency**: Concurrent request tests ensure thread safety

## 🛡️ Security

- **Input Validation**: All inputs validated with Pydantic models
- **Error Handling**: No sensitive information leaked in error messages
- **Type Safety**: Strong typing prevents common vulnerabilities

## 📝 License

This project is available for educational and demonstration purposes.

---

**Happy calculating! 🧮**