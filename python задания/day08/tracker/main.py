"""Точка входа «Учёта расходов» (день 8): модули, JSON, защита от ошибок."""
import datetime

from reports import most_expensive, show_all, totals_by_category
from storage import load_expenses, save_expenses

CATEGORIES = ["еда", "транспорт", "жильё", "развлечения", "другое"]


def read_amount():
    """Сумма — положительное число, переспрашивает при ошибке."""
    while True:
        raw = input("Сумма: ").replace(",", ".")
        try:
            amount = float(raw)
        except ValueError:
            print("Это не число, попробуйте ещё раз")
            continue
        if amount <= 0:
            print("Сумма должна быть положительной")
            continue
        return amount


def read_category():
    """Категория — только из фиксированного списка."""
    while True:
        category = input(f"Категория {CATEGORIES}: ").strip().lower()
        if category in CATEGORIES:
            return category
        print("Такой категории нет, выберите из списка")


def add_expense(expenses):
    """Добавить расход и сразу сохранить в JSON."""
    expenses.append({
        "date": datetime.date.today().isoformat(),
        "category": read_category(),
        "amount": read_amount(),
        "comment": input("Комментарий (можно пустой): "),
    })
    save_expenses(expenses)
    print("Расход добавлен")


def delete_expense(expenses):
    """Удалить расход по номеру и сохранить."""
    lines = show_all(expenses)
    for line in lines:
        print(line)
    if not expenses:
        return
    raw = input("Номер расхода для удаления: ")
    if raw.isdigit() and 1 <= int(raw) <= len(expenses):
        removed = expenses.pop(int(raw) - 1)
        save_expenses(expenses)
        print("Удалено:", removed["category"], f"{removed['amount']:.2f} ₽")
    else:
        print("Нет расхода с таким номером")


MENU = """
--- Меню ---
1 — добавить расход
2 — показать все
3 — итог по категориям
4 — самая дорогая трата
5 — удалить по номеру
6 — выход"""


def main():
    expenses = load_expenses()
    print("Добро пожаловать в «Учёт расходов»! (данные: expenses.json)")
    while True:
        print(MENU)
        choice = input("> ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            lines = show_all(expenses)
            if not lines:
                print("Расходов пока нет")
            for line in lines:
                print(line)
        elif choice == "3":
            totals = totals_by_category(expenses)
            if not totals:
                print("Расходов пока нет")
            for category, total in totals.items():
                print(f"  {category:<12} {total:.2f} ₽")
        elif choice == "4":
            best = most_expensive(expenses)
            if best is None:
                print("Расходов пока нет")
            else:
                print("Самая дорогая трата:", best["category"],
                      f"{best['amount']:.2f} ₽ —", best["comment"])
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("До встречи!")
            break
        else:
            print("Нет такой команды, введите 1–6")


if __name__ == "__main__":
    main()
