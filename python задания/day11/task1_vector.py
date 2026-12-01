"""Задание 1: класс Vector2D с +, -, * (на число), ==, abs() и красивым __repr__."""
import math


class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector2D({self.x}, {self.y})"

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, number):
        return Vector2D(self.x * number, self.y * number)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __abs__(self):
        return math.hypot(self.x, self.y)  # длина вектора


if __name__ == "__main__":
    a = Vector2D(3, 4)
    b = Vector2D(1, 2)
    print(a + b)                 # Vector2D(4, 6)
    print(a - b)                 # Vector2D(2, 2)
    print(a * 2)                 # Vector2D(6, 8)
    print(a == Vector2D(3, 4))   # True
    print(abs(a))                # 5.0
