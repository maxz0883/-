"""Задание 1: класс Rectangle с методами area(), perimeter(), is_square()."""


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Площадь."""
        return self.width * self.height

    def perimeter(self):
        """Периметр."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Является ли прямоугольник квадратом."""
        return self.width == self.height


if __name__ == "__main__":
    rect = Rectangle(4, 6)
    print("Площадь:", rect.area())
    print("Периметр:", rect.perimeter())
    print("Квадрат?", rect.is_square())

    square = Rectangle(5, 5)
    print("Квадрат?", square.is_square())
