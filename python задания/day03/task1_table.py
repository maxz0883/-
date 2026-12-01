"""Задание 1: таблица умножения 10×10 вложенными циклами с выравниванием f"{x:4}"."""
for row in range(1, 11):
    for col in range(1, 11):
        print(f"{row * col:4}", end="")
    print()
