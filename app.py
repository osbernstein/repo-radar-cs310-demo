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
        raise ValueError("ERROR: cannot divide by zero")
    return a / b


def power(base, exp):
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
