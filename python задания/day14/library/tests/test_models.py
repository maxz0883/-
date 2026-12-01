"""Тесты моделей (dataclasses)."""
from models import Book, Loan, Reader


def test_book_available_by_default():
    book = Book(1, "Мастер и Маргарита", "Булгаков")
    assert book.available is True


def test_book_equality():
    assert Book(1, "А", "Б") == Book(1, "А", "Б")


def test_book_repr_contains_title():
    assert "Мастер" in repr(Book(1, "Мастер и Маргарита", "Булгаков"))


def test_loan_not_returned_by_default():
    loan = Loan(1, 1, "2026-01-01")
    assert loan.returned_at is None


def test_reader_fields():
    reader = Reader(1, "Иван")
    assert reader.reader_id == 1
    assert reader.name == "Иван"
