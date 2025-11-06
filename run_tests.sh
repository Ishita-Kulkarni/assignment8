#!/bin/bash

# FastAPI Calculator Test Runner
# This script runs different types of tests for the calculator application

set -e  # Exit on any error

echo "🧮 FastAPI Calculator Test Runner"
echo "================================="

# Activate virtual environment
source venv/bin/activate

# Function to run tests with proper formatting
run_tests() {
    local test_type=$1
    local test_files=$2
    local description=$3
    
    echo ""
    echo "🔬 Running $test_type Tests"
    echo "----------------------------------------"
    echo "$description"
    echo ""
    
    python -m pytest $test_files -v --tb=short
    echo ""
}

# Parse command line arguments
case "${1:-all}" in
    "unit")
        run_tests "Unit" "test_operations.py" "Testing individual calculator functions in operations.py"
        ;;
    "integration")
        run_tests "Integration" "test_main.py" "Testing FastAPI endpoints with TestClient"
        ;;
    "e2e")
        run_tests "End-to-End" "test_e2e.py::TestAPIEndpointsE2E" "Testing API endpoints with real HTTP requests"
        ;;
    "e2e-browser")
        run_tests "End-to-End Browser" "test_e2e.py::TestHomePage test_e2e.py::TestAPIDocumentation" "Testing browser interactions with Playwright"
        ;;
    "all")
        run_tests "Unit" "test_operations.py" "Testing individual calculator functions in operations.py"
        run_tests "Integration" "test_main.py" "Testing FastAPI endpoints with TestClient"
        run_tests "End-to-End API" "test_e2e.py::TestAPIEndpointsE2E" "Testing API endpoints with real HTTP requests"
        ;;
    "coverage")
        echo ""
        echo "📊 Running All Tests with Coverage Report"
        echo "----------------------------------------"
        python -m pytest test_operations.py test_main.py --cov=. --cov-report=html --cov-report=term-missing
        echo ""
        echo "📄 Coverage report generated in htmlcov/index.html"
        ;;
    "help"|"-h"|"--help")
        echo ""
        echo "Usage: $0 [test_type]"
        echo ""
        echo "Test Types:"
        echo "  unit        - Run unit tests only (test_operations.py)"
        echo "  integration - Run integration tests only (test_main.py)" 
        echo "  e2e         - Run E2E API tests (no browser automation)"
        echo "  e2e-browser - Run E2E browser tests (requires display)"
        echo "  all         - Run unit, integration, and E2E API tests (default)"
        echo "  coverage    - Run tests with coverage report"
        echo "  help        - Show this help message"
        echo ""
        echo "Examples:"
        echo "  $0                    # Run all main tests"
        echo "  $0 unit              # Run only unit tests"
        echo "  $0 coverage          # Run tests with coverage"
        echo ""
        ;;
    *)
        echo "❌ Unknown test type: $1"
        echo "Run '$0 help' for usage information"
        exit 1
        ;;
esac

echo "✅ Test run completed!"