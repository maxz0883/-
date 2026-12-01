"""Задание 4: генератор chunks(items, size) — делит список на порции по size элементов."""


def chunks(items, size):
    for start in range(0, len(items), size):
        yield items[start:start + size]


if __name__ == "__main__":
    numbers = list(range(1, 11))
    for portion in chunks(numbers, 3):
        print(portion)

    print(list(chunks("abcdef", 2)))
