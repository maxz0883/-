"""Задание 2б: тот же калькулятор на match/case (Python 3.10+)."""
a = float(input("Первое число: "))
op = input("Операция (+ - * /): ")
b = float(input("Второе число: "))

match op:
    case "+":
        print(a + b)
    case "-":
        print(a - b)
    case "*":
        print(a * b)
    case "/":
        if b == 0:
            print("На ноль делить нельзя")
        else:
            print(a / b)
    case _:
        print("Неизвестная операция")
