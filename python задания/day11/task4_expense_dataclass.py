"""Задание 4: Expense из проекта на @dataclass — __init__, __repr__, __eq__ бесплатно."""
from dataclasses import dataclass


@dataclass
class Expense:
    date: str
    category: str
    amount: float
    comment: str = ""


if __name__ == "__main__":
    first = Expense("2026-12-01", "еда", 250.0, "кофе")
    same = Expense("2026-12-01", "еда", 250.0, "кофе")

    print(first)                        # красивый __repr__ сгенерирован
    print("Одинаковые:", first == same)  # __eq__ тоже сгенерирован

    expenses = [first, Expense("2026-12-01", "транспорт", 80.0)]
    print("Самая дорогая:", max(expenses, key=lambda e: e.amount).category)
