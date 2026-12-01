"""Задание 4: все простые числа до N; проверка через for ... else."""
limit = int(input("N: "))

for candidate in range(2, limit + 1):
    for divisor in range(2, int(candidate ** 0.5) + 1):
        if candidate % divisor == 0:
            break  # нашли делитель — число не простое
    else:
        # else срабатывает, если break не было: делителей не нашли
        print(candidate, end=" ")
print()
