"""
Calculator operations module

This module contains all the mathematical operations used by the calculator.
Separated into its own module to facilitate unit testing.
"""
import math
from typing import Union


class CalculatorError(Exception):
    """Custom exception for calculator operations"""
    pass


def add(a: float, b: float) -> float:
    """
    Add two numbers
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Sum of a and b
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """
    Subtract second number from first
    
    Args:
        a: First number (minuend)
        b: Second number (subtrahend)
        
    Returns:
        Difference of a and b
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Product of a and b
    """
    return a * b


def divide(a: float, b: float) -> float:
    """
    Divide first number by second
    
    Args:
        a: Dividend
        b: Divisor
        
    Returns:
        Quotient of a divided by b
        
    Raises:
        CalculatorError: If b is zero (division by zero)
    """
    if b == 0:
        raise CalculatorError("Division by zero is not allowed")
    return a / b


def power(a: float, b: float) -> float:
    """
    Raise first number to the power of second
    
    Args:
        a: Base
        b: Exponent
        
    Returns:
        a raised to the power of b
        
    Raises:
        CalculatorError: If result is too large to compute
    """
    try:
        result = a ** b
        # Check for infinity or overflow
        if math.isinf(result) or result > 1e308:
            raise CalculatorError("Result is too large to compute")
        return result
    except OverflowError:
        raise CalculatorError("Result is too large to compute")


def square_root(number: float) -> float:
    """
    Calculate square root of a number
    
    Args:
        number: Number to calculate square root of
        
    Returns:
        Square root of the number
        
    Raises:
        CalculatorError: If number is negative
    """
    if number < 0:
        raise CalculatorError("Cannot calculate square root of negative number")
    return math.sqrt(number)


def absolute_value(number: float) -> float:
    """
    Calculate absolute value of a number
    
    Args:
        number: Input number
        
    Returns:
        Absolute value of the number
    """
    return abs(number)


def factorial(number: int) -> int:
    """
    Calculate factorial of a number
    
    Args:
        number: Non-negative integer
        
    Returns:
        Factorial of the number
        
    Raises:
        CalculatorError: If number is negative or not an integer
    """
    if not isinstance(number, int) or number < 0:
        raise CalculatorError("Factorial requires a non-negative integer")
    return math.factorial(number)


def logarithm(number: float, base: float = math.e) -> float:
    """
    Calculate logarithm of a number
    
    Args:
        number: Number to calculate log of
        base: Base of logarithm (default: e for natural log)
        
    Returns:
        Logarithm of number with given base
        
    Raises:
        CalculatorError: If number <= 0 or base <= 0 or base == 1
    """
    if number <= 0:
        raise CalculatorError("Cannot calculate logarithm of non-positive number")
    if base <= 0 or base == 1:
        raise CalculatorError("Invalid logarithm base")
    
    if base == math.e:
        return math.log(number)
    else:
        return math.log(number) / math.log(base)