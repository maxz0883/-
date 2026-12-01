"""Задание 3: BankAccount со свойством balance только для чтения —
изменить его можно лишь через deposit и withdraw.
"""
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance  # «внутренний» атрибут
        self.history = []

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        self._balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("Недостаточно средств")
        self._balance -= amount
        self.history.append(("withdraw", amount))


if __name__ == "__main__":
    acc = BankAccount("Иван", 1000)
    print("Баланс:", acc.balance)
    acc.deposit(500)
    acc.withdraw(300)
    print("После операций:", acc.balance)

    try:
        acc.balance = 1_000_000  # property без сеттера — присвоить нельзя
    except AttributeError as error:
        print("Напрямую менять нельзя:", error)

    print("История:", acc.history)
