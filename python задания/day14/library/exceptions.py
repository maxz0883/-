"""Свои исключения для всех ошибочных ситуаций библиотеки."""


class LibraryError(Exception):
    """Базовая ошибка библиотеки."""


class BookNotFoundError(LibraryError):
    """Книга с таким номером не найдена."""


class BookNotAvailableError(LibraryError):
    """Книга сейчас на руках (или её нет в активной выдаче)."""


class ReaderNotFoundError(LibraryError):
    """Читатель с таким номером не найден."""


class ReaderLimitError(LibraryError):
    """Превышен лимит: не больше 3 книг одновременно."""
