"""Задание 4: функция безопасного ввода ask_int(prompt, min_value, max_value)."""


def ask_int(prompt, min_value, max_value):
    """Переспрашивает, пока не получит целое число в диапазоне."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Это не целое число, попробуйте ещё раз")
            continue
        if min_value <= value <= max_value:
            return value
        print(f"Число должно быть от {min_value} до {max_value}")


if __name__ == "__main__":
    age = ask_int("Возраст (1–120): ", 1, 120)
    print("Спасибо, вам", age)
