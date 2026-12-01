"""Точка входа: запуск CLI с JSON-хранилищем."""
from cli import run_cli
from services import Library
from storage import JsonStorage

if __name__ == "__main__":
    run_cli(Library(JsonStorage("library.json")))
