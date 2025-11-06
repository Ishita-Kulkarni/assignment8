from pydantic import BaseModel
from typing import Union


class CalculationRequest(BaseModel):
    """Model for calculator operation requests"""
    a: float
    b: float


class CalculationResponse(BaseModel):
    """Model for calculator operation responses"""
    result: float
    operation: str
    operands: dict


class SingleNumberRequest(BaseModel):
    """Model for single number operations like square root"""
    number: float


class SingleNumberResponse(BaseModel):
    """Model for single number operation responses"""
    result: float
    operation: str
    operand: float


class ErrorResponse(BaseModel):
    """Model for error responses"""
    error: str
    message: str