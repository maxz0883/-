"""Меню и ввод пользователя. CLI перехватывает все LibraryError и не падает."""
from __future__ import annotations

from exceptions import LibraryError
from services import Library
from storage import Storage


def ask_int(prompt: str, min_value: int | None = None) -> int:
    """Переспрашивает, пока не получит целое число."""
    while True:
        raw = input(prompt)
        try:
            value = int(raw)
        except ValueError:
            print("Введите целое число")
            continue
        if min_value is not None and value < min_value:
            print(f"Число должно быть не меньше {min_value}")
            continue
        return value


MENU = """
--- Библиотека ---
1 — добавить книгу
2 — удалить книгу
3 — найти книги (по названию или автору)
4 — показать доступные
5 — зарегистрировать читателя
6 — выдать книгу
7 — вернуть книгу
8 — список просроченных
0 — выход"""


def run_cli(library: Library) -> None:
    print("Добро пожаловать в библиотеку!")
    while True:
        print(MENU)
        choice = input("> ").strip()
        try:
            if choice == "1":
                title = input("Название: ")
                author = input("Автор: ")
                book = library.add_book(title, author)
                print(f"Добавлена книга №{book.book_id}: «{book.title}»")
            elif choice == "2":
                book_id = ask_int("Номер книги: ", 1)
                library.remove_book(book_id)
                print("Книга удалена")
            elif choice == "3":
                query = input("Что искать: ")
                found = library.find_books(query)
                if not found:
                    print("Ничего не найдено")
                for book in found:
                    status = "доступна" if book.available else "на руках"
                    print(f"№{book.book_id} «{book.title}», {book.author} — {status}")
            elif choice == "4":
                available = library.available_books()
                if not available:
                    print("Доступных книг нет")
                for book in available:
                    print(f"№{book.book_id} «{book.title}», {book.author}")
            elif choice == "5":
                reader = library.register_reader(input("Имя читателя: "))
                print(f"Читатель №{reader.reader_id}: {reader.name}")
            elif choice == "6":
                book_id = ask_int("Номер книги: ", 1)
                reader_id = ask_int("Номер читателя: ", 1)
                library.issue_book(book_id, reader_id)
                print("Книга выдана. Срок возврата — 14 дней.")
            elif choice == "7":
                book_id = ask_int("Номер книги: ", 1)
                reader_id = ask_int("Номер читателя: ", 1)
                library.return_book(book_id, reader_id)
                print("Книга возвращена")
            elif choice == "8":
                overdue = list(library.overdue_loans())
                if not overdue:
                    print("Просроченных выдач нет")
                for loan, days in overdue:
                    print(f"Книга №{loan.book_id} у читателя №{loan.reader_id}: "
                          f"просрочена на {days} дн.")
            elif choice == "0":
                print("До встречи!")
                break
            else:
                print("Нет такой команды")
        except LibraryError as error:
            print("Ошибка:", error)
