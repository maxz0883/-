"""Задание 1: декоратор @log_calls — печатает имя функции, аргументы и результат."""
from functools import wraps


def log_calls(func):
    @wraps(func)  # сохраняет имя и docstring исходной функции
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"{func.__name__}({args}, {kwargs}) → {result}")
        return result

    return wrapper


@log_calls
def add(a, b):
    return a + b


@log_calls
def greet(name):
    return f"Привет, {name}!"


if __name__ == "__main__":
    add(2, 3)
    add("ab", "cd")
    greet("Аня")
    print("Имя функции сохранилось:", add.__name__)  # add, а не wrapper
