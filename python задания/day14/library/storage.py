"""Абстрактное хранилище Storage + JsonStorage.

Library работает с любым Storage, для тестов есть InMemoryStorage.
"""
import json
from abc import ABC, abstractmethod
from pathlib import Path


class Storage(ABC):
    @abstractmethod
    def save(self, data: dict) -> None:
        """Сохранить все данные библиотеки."""

    @abstractmethod
    def load(self) -> dict:
        """Загрузить данные; если их нет — вернуть пустой словарь."""


class JsonStorage(Storage):
    def __init__(self, path: str = "library.json"):
        self.path = Path(path)

    def save(self, data: dict) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self) -> dict:
        try:
            with self.path.open(encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
        except json.JSONDecodeError:
            print("Файл данных повреждён — начинаем с пустой библиотеки")
            return {}


class InMemoryStorage(Storage):
    """Хранилище в памяти — используется в тестах."""

    def __init__(self):
        self.data: dict = {}

    def save(self, data: dict) -> None:
        self.data = data

    def load(self) -> dict:
        return self.data
