"""Задание 3: развернуть список тремя способами: срезом, методом, циклом."""
numbers = [1, 2, 3, 4, 5]

# 1) срезом — возвращает новый список
print("Срез:  ", numbers[::-1])

# 2) методом reverse() — переворачивает на месте
copy = numbers.copy()
copy.reverse()
print("Метод: ", copy)

# 3) циклом — идём с последнего индекса к первому
manual = []
for index in range(len(numbers) - 1, -1, -1):
    manual.append(numbers[index])
print("Цикл:  ", manual)
