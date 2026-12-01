"""Book, Reader, Loan — dataclasses."""
from dataclasses import dataclass, field


@dataclass
class Book:
    book_id: int
    title: str
    author: str
    available: bool = True


@dataclass
class Reader:
    reader_id: int
    name: str


@dataclass
class Loan:
    book_id: int
    reader_id: int
    issued_at: str                    # дата выдачи, ISO «ГГГГ-ММ-ДД»
    returned_at: str | None = field(default=None)  # None — книга ещё на руках
