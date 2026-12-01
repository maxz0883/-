"""Library: выдача, возврат, поиск, отчёты. Работает с любым Storage.

Здесь же свой декоратор log_operation (логирование операций в файл)
и генератор overdue_loans (обход просроченных выдач).
"""
from __future__ import annotations

from collections.abc import Iterator
from datetime import date
from functools import wraps
from pathlib import Path

from exceptions import (
    BookNotAvailableError,
    BookNotFoundError,
    ReaderLimitError,
    ReaderNotFoundError,
)
from models import Book, Loan, Reader
from storage import Storage

LOAN_DAYS = 14  # срок выдачи
MAX_BOOKS = 3   # лимит книг у одного читателя
LOG_FILE = Path("library.log")


def log_operation(func):
    """Декоратор: дописывает выполненную операцию в лог-файл."""

    @wraps(func)
    def wrapper(self, *args, **kwargs):
        result = func(self, *args, **kwargs)
        with LOG_FILE.open("a", encoding="utf-8") as f:
            f.write(f"{date.today()} {func.__name__}{args}{kwargs}\n")
        return result

    return wrapper


class Library:
    def __init__(self, storage: Storage) -> None:
        self.storage = storage
        self.books: dict[int, Book] = {}
        self.readers: dict[int, Reader] = {}
        self.loans: list[Loan] = []
        self.load()

    # ---------- сохранение и загрузка ----------

    def load(self) -> None:
        data = self.storage.load()
        self.books = {}
        for item in data.get("books", []):
            book = Book(**item)
            self.books[book.book_id] = book
        self.readers = {}
        for item in data.get("readers", []):
            reader = Reader(**item)
            self.readers[reader.reader_id] = reader
        self.loans = [Loan(**item) for item in data.get("loans", [])]

    def save(self) -> None:
        data = {
            "books": [book.__dict__ for book in self.books.values()],
            "readers": [reader.__dict__ for reader in self.readers.values()],
            "loans": [loan.__dict__ for loan in self.loans],
        }
        self.storage.save(data)

    # ---------- книги ----------

    def _get_book(self, book_id: int) -> Book:
        if book_id not in self.books:
            raise BookNotFoundError(f"Книга №{book_id} не найдена")
        return self.books[book_id]

    def _get_reader(self, reader_id: int) -> Reader:
        if reader_id not in self.readers:
            raise ReaderNotFoundError(f"Читатель №{reader_id} не найден")
        return self.readers[reader_id]

    @log_operation
    def add_book(self, title: str, author: str) -> Book:
        book_id = max(self.books, default=0) + 1
        book = Book(book_id, title, author)
        self.books[book_id] = book
        self.save()
        return book

    @log_operation
    def remove_book(self, book_id: int) -> None:
        book = self._get_book(book_id)
        if not book.available:
            raise BookNotAvailableError(f"Книга «{book.title}» сейчас на руках, удалить нельзя")
        del self.books[book_id]
        self.save()

    def find_books(self, query: str) -> list[Book]:
        """Найти по названию или автору, без учёта регистра."""
        query = query.lower()
        return [
            book for book in self.books.values()
            if query in book.title.lower() or query in book.author.lower()
        ]

    def available_books(self) -> list[Book]:
        return [book for book in self.books.values() if book.available]

    # ---------- читатели ----------

    @log_operation
    def register_reader(self, name: str) -> Reader:
        reader_id = max(self.readers, default=0) + 1
        reader = Reader(reader_id, name)
        self.readers[reader_id] = reader
        self.save()
        return reader

    # ---------- выдача и возврат ----------

    @log_operation
    def issue_book(self, book_id: int, reader_id: int) -> Loan:
        book = self._get_book(book_id)
        self._get_reader(reader_id)
        if not book.available:
            raise BookNotAvailableError(f"Книга «{book.title}» уже выдана")

        active = sum(
            1 for loan in self.loans
            if loan.reader_id == reader_id and loan.returned_at is None
        )
        if active >= MAX_BOOKS:
            raise ReaderLimitError(
                f"У читателя №{reader_id} уже {MAX_BOOKS} книги — лимит"
            )

        loan = Loan(book_id, reader_id, date.today().isoformat())
        self.loans.append(loan)
        book.available = False
        self.save()
        return loan

    @log_operation
    def return_book(self, book_id: int, reader_id: int) -> Loan:
        book = self._get_book(book_id)
        self._get_reader(reader_id)
        for loan in self.loans:
            if (loan.book_id == book_id and loan.reader_id == reader_id
                    and loan.returned_at is None):
                loan.returned_at = date.today().isoformat()
                book.available = True
                self.save()
                return loan
        raise BookNotAvailableError(f"У читателя №{reader_id} нет книги №{book_id}")

    # ---------- отчёты ----------

    def overdue_loans(self) -> Iterator[tuple[Loan, int]]:
        """Генератор: выдаёт пары (выдача, дней просрочки) для каждой просроченной."""
        today = date.today()
        for loan in self.loans:
            if loan.returned_at is None:
                days_out = (today - date.fromisoformat(loan.issued_at)).days
                if days_out > LOAN_DAYS:
                    yield loan, days_out
