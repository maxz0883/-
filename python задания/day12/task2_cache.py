"""Задание 2: декоратор @cache своими руками (словарь в замыкании) и сравнение скорости
рекурсивного Фибоначчи: без кэша → свой @cache → functools.lru_cache.
"""
import time
from functools import lru_cache


def make_cache(func):
    """Декоратор-кэш: словарь живёт в замыкании."""
    cache = {}

    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    return wrapper


def fib_plain(n):
    if n <= 1:
        return n
    return fib_plain(n - 1) + fib_plain(n - 2)


@make_cache
def fib_mine(n):
    if n <= 1:
        return n
    return fib_mine(n - 1) + fib_mine(n - 2)


@lru_cache(maxsize=None)
def fib_lru(n):
    if n <= 1:
        return n
    return fib_lru(n - 1) + fib_lru(n - 2)


def measure(name, func, arg):
    start = time.perf_counter()
    result = func(arg)
    elapsed = time.perf_counter() - start
    print(f"{name:<12} fib({arg}) = {result} за {elapsed:.4f} с")


if __name__ == "__main__":
    measure("без кэша", fib_plain, 28)
    measure("свой cache", fib_mine, 28)
    measure("lru_cache", fib_lru, 28)
