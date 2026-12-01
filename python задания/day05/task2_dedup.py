"""Задание 2: удалить дубликаты из списка, сохранив порядок."""
numbers = [3, 1, 2, 3, 4, 2, 5, 1]
print("Было: ", numbers)

unique = []
for number in numbers:
    if number not in unique:
        unique.append(number)

print("Стало:", unique)
