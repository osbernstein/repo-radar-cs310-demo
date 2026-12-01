"""Simple calculator: basic math helpers."""
import math


def add(a, b):
    """Return a + b."""
    return a + b


def subtract(a, b):
    """Return a - b."""
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("ERROR: cannot divide by zero")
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
        raise ValueError("ln needs x > 0")
    return math.log(x)


def log(x, base=10):
    if x <= 0:
        raise ValueError("ERROR: log is only defined for x > 0")
    return math.log(x, base)

def cube_root(x):
    return power(x, 1 / 3)
