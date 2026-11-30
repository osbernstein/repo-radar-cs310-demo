import random

import math

import pytest

import app


def test_add():
    assert app.add(2, 3) == 5


def test_flaky():
    # Fails about half the time on purpose, for the flaky-test demo.
    assert random.random() < 0.5

def test_basic_ops():
    assert app.add(2, 3) == 5
    assert app.subtract(5, 3) == 2
    assert app.multiply(4, 3) == 12
    assert app.divide(10, 4) == 2.5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        app.divide(1, 0)


def test_power_and_sqrt():
    assert app.power(2, 10) == 1024
    assert app.sqrt(16) == 4


def test_sqrt_negative():
    with pytest.raises(ValueError):
        app.sqrt(-1)


def test_logs():
    assert app.ln(math.e) == pytest.approx(1)
    assert app.log(1000) == pytest.approx(3)
    assert app.log(8, 2) == pytest.approx(3)


def test_log_of_zero():
    with pytest.raises(ValueError):
        app.ln(0)