"""Задание 4: композиция — Car содержит Engine и четыре Wheel, start() делегирует двигателю."""


class Engine:
    def __init__(self, power=150):
        self.power = power
        self.running = False

    def start(self):
        self.running = True
        print(f"Двигатель на {self.power} л.с. запущен")


class Wheel:
    def __init__(self, position):
        self.position = position

    def spin(self):
        print(f"Колесо {self.position} крутится")


class Car:
    def __init__(self):
        # композиция: автомобиль «имеет» двигатель и колёса
        self.engine = Engine()
        self.wheels = []
        for position in ("переднее-левое", "переднее-правое",
                         "заднее-левое", "заднее-правое"):
            self.wheels.append(Wheel(position))

    def start(self):
        self.engine.start()  # делегирование работы двигателю


if __name__ == "__main__":
    car = Car()
    car.start()
    for wheel in car.wheels:
        wheel.spin()
