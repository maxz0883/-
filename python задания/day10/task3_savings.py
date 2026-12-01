"""Задание 3: SavingsAccount(BankAccount) — проценты и запрет снятия больше 3 раз в месяц."""


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Недостаточно средств")
        self.balance -= amount


class SavingsAccount(BankAccount):
    WITHDRAWALS_PER_MONTH = 3

    def __init__(self, owner, balance=0, rate=0.05):
        super().__init__(owner, balance)
        self.rate = rate
        self.withdrawals_this_month = 0

    def add_interest(self):
        """Начислить проценты на баланс."""
        interest = self.balance * self.rate
        self.balance += interest
        return interest

    def withdraw(self, amount):
        # переопределяем метод родителя и добавляем своё правило
        if self.withdrawals_this_month >= self.WITHDRAWALS_PER_MONTH:
            raise ValueError("Больше 3 снятий в месяц нельзя")
        super().withdraw(amount)
        self.withdrawals_this_month += 1


if __name__ == "__main__":
    savings = SavingsAccount("Иван", 10000, rate=0.1)
    print("Проценты начислены:", savings.add_interest())

    for i in range(3):
        savings.withdraw(1000)
        print(f"Снятие {i + 1}: баланс {savings.balance}")

    try:
        savings.withdraw(1000)
    except ValueError as error:
        print("Ошибка:", error)
