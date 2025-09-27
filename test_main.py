import pytest
from main import sum_of_numbers, factorial, find_first_negative


def test_sum_of_numbers():
    """Тест: Сума чисел у списку"""
    assert sum_of_numbers([1, 2, 3, 4, 5]) == 15
    assert sum_of_numbers([]) == 0
    assert sum_of_numbers([-1, -2, -3]) == -6
    assert sum_of_numbers([10]) == 10
    assert sum_of_numbers([0, 0, 0]) == 0
    assert sum_of_numbers([100, 200, 300]) == 600


def test_factorial():
    """Тест: Факторіал числа"""
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(3) == 6
    assert factorial(4) == 24
    assert factorial(6) == 720


def test_find_first_negative():
    """Тест: Пошук першого від'ємного числа"""
    assert find_first_negative([1, 2, -3, 4]) == 2
    assert find_first_negative([-1, 2, 3]) == 0
    assert find_first_negative([1, 2, 3]) == -1
    assert find_first_negative([]) == -1
    assert find_first_negative([0, 0, -5]) == 2


def test_sum_edge_cases():
    """Тест: Граничні випадки для суми"""
    assert sum_of_numbers([42]) == 42
    assert sum_of_numbers([-5, -10]) == -15
    assert sum_of_numbers([0]) == 0
    assert sum_of_numbers([1, -1, 2, -2]) == 0


def test_factorial_edge_cases():
    """Тест: Граничні випадки для факторіалу"""
    assert factorial(-1) == 1  # Від'ємні числа повертають 1
    assert factorial(-5) == 1
    assert factorial(2) == 2
    assert factorial(7) == 5040


def test_find_negative_edge_cases():
    """Тест: Граничні випадки пошуку від'ємного числа"""
    assert find_first_negative([0, 0, 0]) == -1
    assert find_first_negative([-7]) == 0
    assert find_first_negative([5, 4, 3, 2, 1]) == -1
    assert find_first_negative([10, -5, -3]) == 1