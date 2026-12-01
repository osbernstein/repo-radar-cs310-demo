"""Equation solver built on the calculator helpers in app.py."""
import cmath

import app


def solve_linear(a, b):
    """Solve a*x + b = 0. Returns the single root x."""
    if a == 0:
        if b == 0:
            raise ValueError("every x is a solution (0 = 0)")
        raise ValueError("no solution (a is 0 but b is not)")
    return app.divide(-b, a)


def discriminant(a, b, c):
    return app.subtract(app.power(b, 2), app.multiply(4, app.multiply(a, c)))


def solve_quadratic(a, b, c):
    """Solve a*x^2 + b*x + c = 0.

    Returns a tuple of roots, smallest first:
      - 2 real roots when the discriminant is positive
      - 1 real root (repeated) when it is zero
      - 2 complex roots when it is negative
    Falls back to solve_linear when a is 0.
    """
    if a == 0:
        return (solve_linear(b, c),)

    d = discriminant(a, b, c)
    two_a = app.multiply(2, a)

    if d > 0:
        root = app.sqrt(d)
        x1 = app.divide(app.subtract(-b, root), two_a)
        x2 = app.divide(app.add(-b, root), two_a)
        return tuple(sorted((x1, x2)))
    if d == 0:
        return (app.divide(-b, two_a),)

    root = cmath.sqrt(d)  # app.sqrt only handles real numbers
    return ((-b - root) / two_a, (-b + root) / two_a)

