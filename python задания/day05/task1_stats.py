"""Задание 1: ввести числа через пробел, вывести среднее, медиану и второе по величине."""
raw = input("Числа через пробел: ")
numbers = []
for item in raw.split():
    numbers.append(float(item))

if len(numbers) < 2:
    print("Нужно хотя бы два числа")
else:
    average = sum(numbers) / len(numbers)

    ordered = sorted(numbers)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 1:
        median = ordered[mid]
    else:
        median = (ordered[mid - 1] + ordered[mid]) / 2

    second_largest = sorted(numbers, reverse=True)[1]

    print(f"Среднее: {average:g}")
    print(f"Медиана: {median:g}")
    print(f"Второе по величине: {second_largest:g}")
