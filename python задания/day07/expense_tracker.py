"""Проект недели: консольный «Учёт расходов».

Расход хранится как словарь {"date", "category", "amount", "comment"},
все расходы — в списке. Каждый пункт меню — отдельная функция,
а main() содержит только цикл меню.
"""
import datetime

CATEGORIES = ["еда", "транспорт", "жильё", "развлечения", "другое"]


def read_amount():
    """Проверка ввода: сумма — положительное число."""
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
    """Проверка ввода: категория — из фиксированного списка."""
    while True:
        category = input(f"Категория {CATEGORIES}: ").strip().lower()
        if category in CATEGORIES:
            return category
        print("Такой категории нет, выберите из списка")


def add_expense(expenses):
    """Добавить расход."""
    expenses.append({
        "date": datetime.date.today().isoformat(),
        "category": read_category(),
        "amount": read_amount(),
        "comment": input("Комментарий (можно пустой): "),
    })
    print("Расход добавлен")


def show_all(expenses):
    """Показать все расходы."""
    if not expenses:
        print("Расходов пока нет")
        return
    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['date']}  {expense['category']:<12} "
              f"{expense['amount']:>10.2f} ₽  {expense['comment']}")


def totals_by_category(expenses):
    """Итог по категориям."""
    if not expenses:
        print("Расходов пока нет")
        return
    totals = {}
    for expense in expenses:
        totals[expense["category"]] = totals.get(expense["category"], 0) + expense["amount"]
    print("Итог по категориям:")
    for category, total in totals.items():
        print(f"  {category:<12} {total:.2f} ₽")


def most_expensive(expenses):
    """Самая дорогая трата."""
    if not expenses:
        print("Расходов пока нет")
        return
    best = expenses[0]
    for expense in expenses:
        if expense["amount"] > best["amount"]:
            best = expense
    print("Самая дорогая трата:", best["category"], f"{best['amount']:.2f} ₽ —", best["comment"])


def delete_expense(expenses):
    """Удалить расход по номеру."""
    show_all(expenses)
    if not expenses:
        return
    raw = input("Номер расхода для удаления: ")
    if raw.isdigit() and 1 <= int(raw) <= len(expenses):
        removed = expenses.pop(int(raw) - 1)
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
    expenses = []
    print("Добро пожаловать в «Учёт расходов»!")
    while True:
        print(MENU)
        choice = input("> ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_all(expenses)
        elif choice == "3":
            totals_by_category(expenses)
        elif choice == "4":
            most_expensive(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("До встречи!")
            break
        else:
            print("Нет такой команды, введите 1–6")


if __name__ == "__main__":
    main()
