"""Задание 3: рекурсия — числа Фибоначчи и сумма элементов вложенного списка."""


def fibonacci(n):
    """n-е число Фибоначчи."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def nested_sum(items):
    """Сумма всех чисел на любой глубине вложенности."""
    total = 0
    for item in items:
        if isinstance(item, list):
            total += nested_sum(item)  # рекурсивный вызов для вложенного списка
        else:
            total += item
    return total


if __name__ == "__main__":
    for i in range(10):
        print(fibonacci(i), end=" ")
    print()

    data = [1, [2, [3, 4]], 5]
    print("Сумма", data, "=", nested_sum(data))
