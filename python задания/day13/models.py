"""Задание 1: аннотации типов во всех функциях и методах BankAccount и ExpenseTracker.

Проверка: mypy models.py
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Expense:
    date: str
    category: str
    amount: float
    comment: str = ""


class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner
        self._balance = balance
        self.history: list[tuple[str, float]] = []

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        self._balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount: float) -> None:
        if amount > self._balance:
            raise ValueError("Недостаточно средств")
        self._balance -= amount
        self.history.append(("withdraw", amount))


class ExpenseTracker:
    """Хранит список расходов, сохраняет и загружает JSON, строит отчёты."""

    def __init__(self, path: str = "expenses.json") -> None:
        self.path = Path(path)
        self.expenses: list[Expense] = []

    def add(self, expense: Expense) -> None:
        self.expenses.append(expense)
        self.save()

    def delete(self, number: int) -> Expense:
        """Удалить по номеру (нумерация с 1)."""
        if not 1 <= number <= len(self.expenses):
            raise ValueError(f"Нет расхода с номером {number}")
        removed = self.expenses.pop(number - 1)
        self.save()
        return removed

    def totals_by_category(self) -> dict[str, float]:
        totals: dict[str, float] = {}
        for expense in self.expenses:
            totals[expense.category] = totals.get(expense.category, 0.0) + expense.amount
        return totals

    def most_expensive(self) -> Expense | None:
        if not self.expenses:
            return None
        best = self.expenses[0]
        for expense in self.expenses:
            if expense.amount > best.amount:
                best = expense
        return best

    def save(self) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            json.dump([asdict(e) for e in self.expenses], f, ensure_ascii=False, indent=2)

    def load(self) -> None:
        """Отсутствующий или битый файл не роняет программу."""
        try:
            with self.path.open(encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            return
        except json.JSONDecodeError:
            return
        self.expenses = [Expense(**item) for item in data]
