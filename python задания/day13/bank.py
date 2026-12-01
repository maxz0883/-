"""Пример аннотаций типов из теории (bank.py)."""
from typing import Optional


def find_user(users: dict[int, str], user_id: int) -> Optional[str]:
    return users.get(user_id)


def average(values: list[float]) -> float:
    if not values:
        raise ValueError("Пустой список")
    return sum(values) / len(values)
