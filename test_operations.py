"""
Unit tests for calculator operations

This module contains comprehensive unit tests for all mathematical operations
in the operations module using pytest.
"""
import pytest
import math
from operations import (
    add, subtract, multiply, divide, power, square_root,
    absolute_value, factorial, logarithm, CalculatorError
)


class TestBasicOperations:
    """Test cases for basic arithmetic operations"""
    
    def test_add_positive_numbers(self):
        """Test addition with positive numbers"""
        assert add(2, 3) == 5
        assert add(10.5, 4.2) == pytest.approx(14.7)
        assert add(0, 5) == 5
    
    def test_add_negative_numbers(self):
        """Test addition with negative numbers"""
        assert add(-2, -3) == -5
        assert add(-5, 3) == -2
        assert add(5, -3) == 2
    
    def test_add_zero(self):
        """Test addition with zero"""
        assert add(0, 0) == 0
        assert add(10, 0) == 10
        assert add(0, -5) == -5
    
    def test_add_large_numbers(self):
        """Test addition with large numbers"""
        assert add(1e10, 1e10) == 2e10
        assert add(999999, 1) == 1000000
    
    def test_subtract_positive_numbers(self):
        """Test subtraction with positive numbers"""
        assert subtract(5, 3) == 2
        assert subtract(10.5, 4.2) == pytest.approx(6.3)
        assert subtract(3, 5) == -2
    
    def test_subtract_negative_numbers(self):
        """Test subtraction with negative numbers"""
        assert subtract(-2, -3) == 1
        assert subtract(-5, 3) == -8
        assert subtract(5, -3) == 8
    
    def test_subtract_zero(self):
        """Test subtraction with zero"""
        assert subtract(0, 0) == 0
        assert subtract(10, 0) == 10
        assert subtract(0, 5) == -5
    
    def test_multiply_positive_numbers(self):
        """Test multiplication with positive numbers"""
        assert multiply(2, 3) == 6
        assert multiply(2.5, 4) == 10.0
        assert multiply(0.1, 0.1) == pytest.approx(0.01)
    
    def test_multiply_negative_numbers(self):
        """Test multiplication with negative numbers"""
        assert multiply(-2, -3) == 6
        assert multiply(-5, 3) == -15
        assert multiply(5, -3) == -15
    
    def test_multiply_zero(self):
        """Test multiplication with zero"""
        assert multiply(0, 5) == 0
        assert multiply(10, 0) == 0
        assert multiply(0, 0) == 0
    
    def test_multiply_one(self):
        """Test multiplication with one"""
        assert multiply(1, 5) == 5
        assert multiply(10, 1) == 10
        assert multiply(-5, 1) == -5


class TestDivision:
    """Test cases for division operations"""
    
    def test_divide_positive_numbers(self):
        """Test division with positive numbers"""
        assert divide(6, 2) == 3
        assert divide(10, 4) == 2.5
        assert divide(1, 3) == pytest.approx(0.3333333333333333)
    
    def test_divide_negative_numbers(self):
        """Test division with negative numbers"""
        assert divide(-6, -2) == 3
        assert divide(-10, 2) == -5
        assert divide(10, -2) == -5
    
    def test_divide_by_one(self):
        """Test division by one"""
        assert divide(5, 1) == 5
        assert divide(-10, 1) == -10
        assert divide(0, 1) == 0
    
    def test_divide_zero_by_number(self):
        """Test dividing zero by a number"""
        assert divide(0, 5) == 0
        assert divide(0, -3) == 0
    
    def test_divide_by_zero_raises_error(self):
        """Test that division by zero raises CalculatorError"""
        with pytest.raises(CalculatorError, match="Division by zero is not allowed"):
            divide(5, 0)
        
        with pytest.raises(CalculatorError, match="Division by zero is not allowed"):
            divide(-10, 0)
        
        with pytest.raises(CalculatorError, match="Division by zero is not allowed"):
            divide(0, 0)


class TestPower:
    """Test cases for exponentiation operations"""
    
    def test_power_positive_numbers(self):
        """Test exponentiation with positive numbers"""
        assert power(2, 3) == 8
        assert power(5, 2) == 25
        assert power(10, 0) == 1
        assert power(2, -2) == 0.25
    
    def test_power_negative_base(self):
        """Test exponentiation with negative base"""
        assert power(-2, 2) == 4
        assert power(-2, 3) == -8
        assert power(-1, 10) == 1
    
    def test_power_zero_base(self):
        """Test exponentiation with zero base"""
        assert power(0, 5) == 0
        assert power(0, 100) == 0
    
    def test_power_fractional_exponent(self):
        """Test exponentiation with fractional exponent"""
        assert power(4, 0.5) == pytest.approx(2.0)
        assert power(8, 1/3) == pytest.approx(2.0)
        assert power(27, 1/3) == pytest.approx(3.0)
    
    def test_power_large_result_raises_error(self):
        """Test that very large results raise CalculatorError"""
        with pytest.raises(CalculatorError, match="Result is too large to compute"):
            power(10, 400)  # This will overflow
        
        with pytest.raises(CalculatorError, match="Result is too large to compute"):
            power(1000, 1000)  # This will overflow


class TestSquareRoot:
    """Test cases for square root operations"""
    
    def test_square_root_positive_numbers(self):
        """Test square root with positive numbers"""
        assert square_root(4) == 2
        assert square_root(9) == 3
        assert square_root(16) == 4
        assert square_root(2) == pytest.approx(1.4142135623730951)
    
    def test_square_root_zero(self):
        """Test square root of zero"""
        assert square_root(0) == 0
    
    def test_square_root_fractional_numbers(self):
        """Test square root with fractional numbers"""
        assert square_root(0.25) == 0.5
        assert square_root(0.04) == pytest.approx(0.2)
    
    def test_square_root_large_numbers(self):
        """Test square root with large numbers"""
        assert square_root(1000000) == 1000
        assert square_root(1e10) == pytest.approx(100000)
    
    def test_square_root_negative_raises_error(self):
        """Test that negative numbers raise CalculatorError"""
        with pytest.raises(CalculatorError, match="Cannot calculate square root of negative number"):
            square_root(-1)
        
        with pytest.raises(CalculatorError, match="Cannot calculate square root of negative number"):
            square_root(-100)


class TestAbsoluteValue:
    """Test cases for absolute value operations"""
    
    def test_absolute_value_positive(self):
        """Test absolute value with positive numbers"""
        assert absolute_value(5) == 5
        assert absolute_value(10.5) == 10.5
    
    def test_absolute_value_negative(self):
        """Test absolute value with negative numbers"""
        assert absolute_value(-5) == 5
        assert absolute_value(-10.5) == 10.5
    
    def test_absolute_value_zero(self):
        """Test absolute value of zero"""
        assert absolute_value(0) == 0
        assert absolute_value(-0) == 0


class TestFactorial:
    """Test cases for factorial operations"""
    
    def test_factorial_small_numbers(self):
        """Test factorial with small numbers"""
        assert factorial(0) == 1
        assert factorial(1) == 1
        assert factorial(2) == 2
        assert factorial(3) == 6
        assert factorial(4) == 24
        assert factorial(5) == 120
    
    def test_factorial_larger_numbers(self):
        """Test factorial with larger numbers"""
        assert factorial(10) == 3628800
        assert factorial(12) == 479001600
    
    def test_factorial_negative_raises_error(self):
        """Test that negative numbers raise CalculatorError"""
        with pytest.raises(CalculatorError, match="Factorial requires a non-negative integer"):
            factorial(-1)
        
        with pytest.raises(CalculatorError, match="Factorial requires a non-negative integer"):
            factorial(-5)
    
    def test_factorial_float_raises_error(self):
        """Test that float numbers raise CalculatorError"""
        with pytest.raises(CalculatorError, match="Factorial requires a non-negative integer"):
            factorial(3.5)
        
        with pytest.raises(CalculatorError, match="Factorial requires a non-negative integer"):
            factorial(2.0)  # Even though mathematically valid, we want strict typing


class TestLogarithm:
    """Test cases for logarithm operations"""
    
    def test_natural_logarithm(self):
        """Test natural logarithm (base e)"""
        assert logarithm(1) == 0
        assert logarithm(math.e) == pytest.approx(1)
        assert logarithm(math.e**2) == pytest.approx(2)
    
    def test_logarithm_base_10(self):
        """Test logarithm with base 10"""
        assert logarithm(1, 10) == 0
        assert logarithm(10, 10) == pytest.approx(1)
        assert logarithm(100, 10) == pytest.approx(2)
        assert logarithm(1000, 10) == pytest.approx(3)
    
    def test_logarithm_base_2(self):
        """Test logarithm with base 2"""
        assert logarithm(1, 2) == 0
        assert logarithm(2, 2) == pytest.approx(1)
        assert logarithm(4, 2) == pytest.approx(2)
        assert logarithm(8, 2) == pytest.approx(3)
    
    def test_logarithm_fractional_numbers(self):
        """Test logarithm with fractional numbers"""
        assert logarithm(0.5, 2) == pytest.approx(-1)
        assert logarithm(0.1, 10) == pytest.approx(-1)
    
    def test_logarithm_negative_number_raises_error(self):
        """Test that negative numbers raise CalculatorError"""
        with pytest.raises(CalculatorError, match="Cannot calculate logarithm of non-positive number"):
            logarithm(-1)
        
        with pytest.raises(CalculatorError, match="Cannot calculate logarithm of non-positive number"):
            logarithm(-10, 2)
    
    def test_logarithm_zero_raises_error(self):
        """Test that zero raises CalculatorError"""
        with pytest.raises(CalculatorError, match="Cannot calculate logarithm of non-positive number"):
            logarithm(0)
        
        with pytest.raises(CalculatorError, match="Cannot calculate logarithm of non-positive number"):
            logarithm(0, 10)
    
    def test_logarithm_invalid_base_raises_error(self):
        """Test that invalid bases raise CalculatorError"""
        with pytest.raises(CalculatorError, match="Invalid logarithm base"):
            logarithm(5, 0)
        
        with pytest.raises(CalculatorError, match="Invalid logarithm base"):
            logarithm(5, -2)
        
        with pytest.raises(CalculatorError, match="Invalid logarithm base"):
            logarithm(5, 1)


class TestEdgeCases:
    """Test cases for edge cases and boundary conditions"""
    
    def test_very_small_numbers(self):
        """Test operations with very small numbers"""
        assert add(1e-10, 1e-10) == pytest.approx(2e-10)
        assert multiply(1e-5, 1e-5) == pytest.approx(1e-10)
    
    def test_very_large_numbers(self):
        """Test operations with very large numbers"""
        assert add(1e10, 1e10) == pytest.approx(2e10)
        assert subtract(1e15, 1e14) == pytest.approx(9e14)
    
    def test_floating_point_precision(self):
        """Test floating point precision issues"""
        # These tests use pytest.approx to handle floating point precision
        assert add(0.1, 0.2) == pytest.approx(0.3)
        assert multiply(0.1, 0.1) == pytest.approx(0.01)
    
    def test_infinity_handling(self):
        """Test handling of infinity values"""
        # Test that operations with infinity work as expected
        assert add(float('inf'), 5) == float('inf')
        assert multiply(float('inf'), 2) == float('inf')
        
        # Division by infinity should give 0
        assert divide(5, float('inf')) == 0
    
    def test_nan_handling(self):
        """Test handling of NaN values"""
        # Operations with NaN should return NaN
        result = add(float('nan'), 5)
        assert math.isnan(result)
        
        result = multiply(float('nan'), 2)
        assert math.isnan(result)


if __name__ == "__main__":
    pytest.main([__file__])