"""Задание 3: «Учёт расходов» на классах Expense и ExpenseTracker.

ExpenseTracker хранит список расходов, сохраняет и загружает JSON,
строит отчёты.
"""
import datetime
import json
from pathlib import Path


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment


class ExpenseTracker:
    def __init__(self, path="expenses.json"):
        self.path = Path(path)
        self.expenses = []

    def add(self, expense):
        self.expenses.append(expense)
        self.save()

    def delete(self, number):
        """Удалить по номеру (нумерация с 1)."""
        if 1 <= number <= len(self.expenses):
            removed = self.expenses.pop(number - 1)
            self.save()
            return removed
        raise IndexError("Нет расхода с таким номером")

    def totals_by_category(self):
        """Словарь «категория → сумма»."""
        totals = {}
        for expense in self.expenses:
            totals[expense.category] = totals.get(expense.category, 0) + expense.amount
        return totals

    def most_expensive(self):
        """Самая дорогая трата или None."""
        if not self.expenses:
            return None
        return max(self.expenses, key=lambda e: e.amount)

    def save(self):
        data = []
        for e in self.expenses:
            data.append({
                "date": e.date,
                "category": e.category,
                "amount": e.amount,
                "comment": e.comment,
            })
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self):
        """Загрузка: нет файла или он битый — начинаем с пустого списка."""
        try:
            with self.path.open(encoding="utf-8") as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return
        self.expenses = [Expense(**item) for item in data]


if __name__ == "__main__":
    tracker = ExpenseTracker("expenses_day9.json")
    tracker.load()
    tracker.add(Expense(datetime.date.today().isoformat(), "еда", 250, "кофе"))
    tracker.add(Expense(datetime.date.today().isoformat(), "транспорт", 80, "метро"))

    print("Всего расходов:", len(tracker.expenses))
    print("Итог по категориям:", tracker.totals_by_category())
    best = tracker.most_expensive()
    print("Самая дорогая:", best.category, best.amount)
    tracker.delete(1)
    print("После удаления:", [e.category for e in tracker.expenses])
