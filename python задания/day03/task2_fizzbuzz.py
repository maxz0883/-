"""Задание 2: FizzBuzz от 1 до 100.

Кратно 3 и 5 — FizzBuzz, только 3 — Fizz, только 5 — Buzz.
"""
for n in range(1, 101):
    if n % 15 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)
