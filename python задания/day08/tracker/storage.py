"""Модуль хранения: сохранение и загрузка расходов в JSON.

Если файла нет или он повреждён, программа не падает.
"""
import json
from pathlib import Path

FILE = Path("expenses.json")


def load_expenses(path=FILE):
    """Загружает расходы; отсутствующий или битый файл даёт пустой список."""
    try:
        with path.open(encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Файл данных повреждён — начинаем с пустого списка")
        return []


def save_expenses(expenses, path=FILE):
    """Сохраняет расходы в JSON (кириллица остаётся читаемой)."""
    with path.open("w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)
