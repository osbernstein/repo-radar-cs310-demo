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


def absolute(x):
    return x if x >= 0 else -x


def factorial(n):
    if n < 0:
        raise ValueError("factorial of a negative number")
    result = 1
    for i in range(2, n + 1):
        result = multiply(result, i)
    return result


def gcd(a, b):
    a, b = absolute(a), absolute(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return absolute(multiply(a, b)) // gcd(a, b)


def mean(values):
    if not values:
        raise ValueError("mean of an empty list")
    return divide(sum(values), len(values))


def median(values):
    if not values:
        raise ValueError("median of an empty list")
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[mid]
    return mean([ordered[mid - 1], ordered[mid]])


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while multiply(i, i) <= n:
        if n % i == 0:
            return False
        i = add(i, 1)
    return True


def round_to(x, places=2):
    factor = power(10, places)
    return divide(round(multiply(x, factor)), factor)


def percent(part, whole):
    return multiply(divide(part, whole), 100)


def clamp(x, low, high):
    if low > high:
        raise ValueError("low must be <= high")
    return max(low, min(x, high))
