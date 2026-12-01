"""TDD: эти тесты написаны раньше реализации slugify() — задание 3 дня 13."""
from slugify import slugify


def test_russian_to_slug():
    assert slugify("Привет, Мир!") == "privet-mir"


def test_latin_stays():
    assert slugify("Hello, World!") == "hello-world"


def test_multiple_spaces_become_one_dash():
    assert slugify("один   два") == "odin-dva"


def test_punctuation_collapses_to_one_dash():
    assert slugify("--Привет!!--") == "privet"


def test_digits_are_kept():
    assert slugify("Дом 10") == "dom-10"


def test_empty_string():
    assert slugify("") == ""
