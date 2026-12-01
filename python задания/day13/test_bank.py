"""Тесты функций из bank.py — запуск: pytest -v"""
import pytest

from bank import average, find_user


def test_average():
    assert average([2, 4, 6]) == 4


def test_average_empty_raises():
    with pytest.raises(ValueError):
        average([])


@pytest.mark.parametrize("values, expected", [
    ([1], 1),
    ([1, 2], 1.5),
    ([-1, 1], 0),
])
def test_average_cases(values, expected):
    assert average(values) == expected


@pytest.fixture
def users():
    return {1: "Иван", 2: "Аня"}


def test_find_user(users):
    assert find_user(users, 1) == "Иван"
    assert find_user(users, 99) is None
