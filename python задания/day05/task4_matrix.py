"""Задание 4: матрица 3×3 — вывести транспонированной и посчитать сумму диагонали."""
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

transposed = []
for column in range(3):
    new_row = []
    for row in matrix:
        new_row.append(row[column])
    transposed.append(new_row)

print("Исходная:")
for row in matrix:
    print(row)

print("Транспонированная:")
for row in transposed:
    print(row)

diagonal = 0
for i in range(3):
    diagonal += matrix[i][i]
print("Сумма главной диагонали:", diagonal)
