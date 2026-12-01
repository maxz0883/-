"""Задание 1: иерархия Employee → Manager, Developer — у каждого своя зарплата."""


class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary


class Manager(Employee):
    def __init__(self, name, base_salary):
        super().__init__(name, base_salary)
        self.subordinates = []  # список подчинённых

    def add_subordinate(self, employee):
        self.subordinates.append(employee)

    def calculate_salary(self):
        # надбавка за каждого подчинённого
        return self.base_salary + len(self.subordinates) * 5000


class Developer(Employee):
    def __init__(self, name, base_salary, level=1):
        super().__init__(name, base_salary)
        self.level = level

    def calculate_salary(self):
        # надбавка 10% за каждый уровень
        return self.base_salary * (1 + 0.1 * self.level)


if __name__ == "__main__":
    dev = Developer("Аня", 150000, level=2)
    dev2 = Developer("Боря", 150000)
    manager = Manager("Иван", 120000)
    manager.add_subordinate(dev)
    manager.add_subordinate(dev2)

    for person in (dev, dev2, manager):
        print(f"{person.name}: {person.calculate_salary():.0f} ₽")
