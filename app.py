"""Simple calculator"""
import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("division by zero is not allowed")
    return a / b


def power(base, exp):
    if base == 0 and exp < 0:
        raise ValueError("0 cannot be raised to a negative power")
    return base ** exp


def sqrt(x):
    if x < 0:
        raise ValueError("ERROR: cannot take sqrt of a negative number")
    return math.sqrt(x)


def ln(x):
    if x <= 0:
        raise ValueError("ERROR: ln is only defined for x > 0")
    return math.log(x)


def log(x, base=10):
    if x <= 0:
        raise ValueError("log is only defined for x > 0")
    if base <= 0 or base == 1:
        raise ValueError("log base must be > 0 and not 1")
    return math.log(x, base)
