"""Модуль отчётов: показать все, итог по категориям, самая дорогая трата."""


def show_all(expenses):
    """Возвращает список строк «номер. дата категория сумма комментарий»."""
    lines = []
    for number, expense in enumerate(expenses, start=1):
        lines.append(
            f"{number}. {expense['date']}  {expense['category']:<12} "
            f"{expense['amount']:>10.2f} ₽  {expense['comment']}"
        )
    return lines


def totals_by_category(expenses):
    """Словарь «категория → сумма»."""
    totals = {}
    for expense in expenses:
        totals[expense["category"]] = totals.get(expense["category"], 0) + expense["amount"]
    return totals


def most_expensive(expenses):
    """Самый большой расход или None, если расходов нет."""
    if not expenses:
        return None
    best = expenses[0]
    for expense in expenses:
        if expense["amount"] > best["amount"]:
            best = expense
    return best
