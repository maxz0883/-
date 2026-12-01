"""Тесты сервиса Library на InMemoryStorage (и один тест на JsonStorage)."""
import pytest
from datetime import date, timedelta

from exceptions import (
    BookNotAvailableError,
    BookNotFoundError,
    ReaderLimitError,
    ReaderNotFoundError,
)
from services import Library
from storage import InMemoryStorage, JsonStorage


@pytest.fixture
def library():
    return Library(InMemoryStorage())


@pytest.fixture
def ready_library(library):
    """Библиотека с одной книгой и одним читателем."""
    library.add_book("Изучаем Python", "Лутц")
    library.register_reader("Иван")
    return library


# ---------- книги ----------

def test_add_book(ready_library):
    book = ready_library.add_book("Django", "Форсье")
    assert len(ready_library.books) == 2
    assert book.book_id == 2


def test_find_books_by_title(library):
    library.add_book("Изучаем Python", "Лутц")
    assert len(library.find_books("python")) == 1


def test_find_books_by_author(library):
    library.add_book("Изучаем Python", "Лутц")
    assert len(library.find_books("лутц")) == 1


def test_find_books_nothing_found(library):
    library.add_book("Изучаем Python", "Лутц")
    assert library.find_books("джанго") == []


def test_available_books(library):
    library.add_book("А", "Автор")
    library.add_book("Б", "Автор")
    assert len(library.available_books()) == 2


# ---------- читатели ----------

def test_register_reader(library):
    reader = library.register_reader("Анна")
    assert reader.reader_id == 1
    assert library.readers[1].name == "Анна"


# ---------- выдача ----------

def test_issue_book_marks_unavailable(ready_library):
    ready_library.issue_book(1, 1)
    assert ready_library.books[1].available is False


def test_issue_unavailable_raises(ready_library):
    ready_library.issue_book(1, 1)
    with pytest.raises(BookNotAvailableError):
        ready_library.issue_book(1, 1)


def test_issue_missing_book_raises(library):
    with pytest.raises(BookNotFoundError):
        library.issue_book(99, 1)


def test_issue_missing_reader_raises(library):
    library.add_book("А", "Автор")
    with pytest.raises(ReaderNotFoundError):
        library.issue_book(1, 99)


def test_reader_limit_three_books(library):
    for i in range(1, 5):
        library.add_book(f"Книга {i}", "Автор")
    library.register_reader("Иван")
    for book_id in (1, 2, 3):
        library.issue_book(book_id, 1)
    with pytest.raises(ReaderLimitError):
        library.issue_book(4, 1)


# ---------- возврат ----------

def test_return_book(ready_library):
    ready_library.issue_book(1, 1)
    ready_library.return_book(1, 1)
    assert ready_library.books[1].available is True


def test_return_without_loan_raises(ready_library):
    with pytest.raises(BookNotAvailableError):
        ready_library.return_book(1, 1)


# ---------- удаление ----------

def test_remove_book(library):
    library.add_book("А", "Автор")
    library.remove_book(1)
    assert library.books == {}


def test_remove_issued_book_raises(ready_library):
    ready_library.issue_book(1, 1)
    with pytest.raises(BookNotAvailableError):
        ready_library.remove_book(1)


def test_remove_missing_book_raises(library):
    with pytest.raises(BookNotFoundError):
        library.remove_book(99)


# ---------- просрочки ----------

def test_overdue_loans(ready_library):
    ready_library.issue_book(1, 1)
    ready_library.loans[0].issued_at = (date.today() - timedelta(days=20)).isoformat()
    overdue = list(ready_library.overdue_loans())
    assert len(overdue) == 1
    assert overdue[0][1] == 20  # дней просрочки


def test_overdue_excludes_fresh_loan(ready_library):
    ready_library.issue_book(1, 1)
    assert list(ready_library.overdue_loans()) == []


# ---------- сохранение ----------

def test_json_storage_roundtrip(tmp_path):
    path = tmp_path / "library.json"
    library = Library(JsonStorage(path))
    library.add_book("Изучаем Python", "Лутц")
    reader = library.register_reader("Иван")
    library.issue_book(1, reader.reader_id)

    restored = Library(JsonStorage(path))
    assert restored.books[1].available is False
    assert restored.loans[0].book_id == 1
    assert restored.readers[1].name == "Иван"
