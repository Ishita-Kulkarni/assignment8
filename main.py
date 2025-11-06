from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
import operations
from models import (
    CalculationRequest, 
    CalculationResponse, 
    SingleNumberRequest, 
    SingleNumberResponse, 
    ErrorResponse
)

# Create FastAPI application instance
app = FastAPI(
    title="FastAPI Calculator",
    description="A simple calculator API built with FastAPI",
    version="1.0.0"
)


@app.get("/", response_class=HTMLResponse)
async def home():
    """Home page with API documentation links"""
    return """
    <html>
        <head>
            <title>FastAPI Calculator</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; }
                h1 { color: #2c3e50; }
                .endpoint { background: #f8f9fa; padding: 15px; margin: 10px 0; border-radius: 5px; }
                .method { font-weight: bold; color: #27ae60; }
                code { background: #ecf0f1; padding: 2px 4px; border-radius: 3px; }
            </style>
        </head>
        <body>
            <h1>🧮 FastAPI Calculator</h1>
            <p>Welcome to the FastAPI Calculator API!</p>
            
            <h2>Available Endpoints:</h2>
            
            <div class="endpoint">
                <span class="method">POST</span> <code>/add</code> - Addition
            </div>
            <div class="endpoint">
                <span class="method">POST</span> <code>/subtract</code> - Subtraction
            </div>
            <div class="endpoint">
                <span class="method">POST</span> <code>/multiply</code> - Multiplication
            </div>
            <div class="endpoint">
                <span class="method">POST</span> <code>/divide</code> - Division
            </div>
            <div class="endpoint">
                <span class="method">POST</span> <code>/power</code> - Exponentiation
            </div>
            <div class="endpoint">
                <span class="method">POST</span> <code>/sqrt</code> - Square Root
            </div>
            
            <h2>API Documentation:</h2>
            <p><a href="/docs">Interactive API Docs (Swagger UI)</a></p>
            <p><a href="/redoc">Alternative API Docs (ReDoc)</a></p>
            
            <h2>Example Usage:</h2>
            <pre>
curl -X POST "http://localhost:8000/add" \\
     -H "Content-Type: application/json" \\
     -d '{"a": 5, "b": 3}'
            </pre>
        </body>
    </html>
    """


@app.post("/add", response_model=CalculationResponse)
async def add_numbers(request: CalculationRequest):
    """Add two numbers"""
    result = operations.add(request.a, request.b)
    return CalculationResponse(
        result=result,
        operation="addition",
        operands={"a": request.a, "b": request.b}
    )


@app.post("/subtract", response_model=CalculationResponse)
async def subtract_numbers(request: CalculationRequest):
    """Subtract second number from first"""
    result = operations.subtract(request.a, request.b)
    return CalculationResponse(
        result=result,
        operation="subtraction",
        operands={"a": request.a, "b": request.b}
    )


@app.post("/multiply", response_model=CalculationResponse)
async def multiply_numbers(request: CalculationRequest):
    """Multiply two numbers"""
    result = operations.multiply(request.a, request.b)
    return CalculationResponse(
        result=result,
        operation="multiplication",
        operands={"a": request.a, "b": request.b}
    )


@app.post("/divide", response_model=CalculationResponse)
async def divide_numbers(request: CalculationRequest):
    """Divide first number by second"""
    try:
        result = operations.divide(request.a, request.b)
        return CalculationResponse(
            result=result,
            operation="division",
            operands={"a": request.a, "b": request.b}
        )
    except operations.CalculatorError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@app.post("/power", response_model=CalculationResponse)
async def power_numbers(request: CalculationRequest):
    """Raise first number to the power of second"""
    try:
        result = operations.power(request.a, request.b)
        return CalculationResponse(
            result=result,
            operation="exponentiation",
            operands={"a": request.a, "b": request.b}
        )
    except operations.CalculatorError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@app.post("/sqrt", response_model=SingleNumberResponse)
async def square_root(request: SingleNumberRequest):
    """Calculate square root of a number"""
    try:
        result = operations.square_root(request.number)
        return SingleNumberResponse(
            result=result,
            operation="square_root",
            operand=request.number
        )
    except operations.CalculatorError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "FastAPI Calculator"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)