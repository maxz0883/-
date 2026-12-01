"""Задание 1: проверка пароля, палиндром и шифр Цезаря из дня 4 — в функциях."""


def password_problems(password):
    """Возвращает список проблем пароля (пустой список — пароль надёжный)."""
    problems = []
    if len(password) < 8:
        problems.append("менее 8 символов")
    if not any(char.isdigit() for char in password):
        problems.append("нет цифры")
    if not any(char.isupper() for char in password):
        problems.append("нет заглавной буквы")
    if not any(char.islower() for char in password):
        problems.append("нет строчной буквы")
    return problems


def is_palindrome(phrase):
    """Палиндром без учёта регистра и пробелов."""
    cleaned = "".join(phrase.lower().split())
    return cleaned == cleaned[::-1]


ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"


def caesar(text, shift):
    """Шифрует текст сдвигом на shift позиций русского алфавита."""
    result = ""
    for char in text:
        lower = char.lower()
        if lower in ALPHABET:
            new = ALPHABET[(ALPHABET.index(lower) + shift) % len(ALPHABET)]
            result += new.upper() if char.isupper() else new
        else:
            result += char
    return result


if __name__ == "__main__":
    print("Проблемы 'Abc12345':", password_problems("Abc12345"))
    print("Проблемы 'abc':      ", password_problems("abc"))

    print("Палиндром?", is_palindrome("А роза упала на лапу Азора"))
    print("Палиндром?", is_palindrome("Привет"))

    encrypted = caesar("Привет", 3)
    print("Шифр:", encrypted, "| Обратно:", caesar(encrypted, -3))
