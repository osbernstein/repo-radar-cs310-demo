import pytest

from solver import discriminant, solve_linear, solve_quadratic


def test_linear():
    assert solve_linear(2, -4) == 2


def test_linear_no_solution():
    with pytest.raises(ValueError):
        solve_linear(0, 5)


def test_linear_infinite_solutions():
    with pytest.raises(ValueError):
        solve_linear(0, 0)


def test_discriminant():
    assert discriminant(1, -3, 2) == 1


def test_quadratic_two_real_roots():
    assert solve_quadratic(1, -3, 2) == (1, 2)


def test_quadratic_one_root():
    assert solve_quadratic(1, -2, 1) == (1,)


def test_quadratic_complex_roots():
    r1, r2 = solve_quadratic(1, 0, 1)
    assert r1 == pytest.approx(-1j) and r2 == pytest.approx(1j)


def test_quadratic_falls_back_to_linear():
    assert solve_quadratic(0, 2, -4) == (2,)
