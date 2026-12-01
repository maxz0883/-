"""Задание 5: класс-итератор Countdown(n) с __iter__ и __next__,
а затем то же самое через генератор — сравните объём кода.
"""
class Countdown:
    def __init__(self, n):
        self.current = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


def countdown(n):
    """Тот же счёт через генератор — в несколько раз меньше кода."""
    while n > 0:
        yield n
        n -= 1


if __name__ == "__main__":
    print("Класс-итератор:", list(Countdown(5)))
    print("Генератор:      ", list(countdown(5)))
