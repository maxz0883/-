"""Задание 2: абстрактный PaymentMethod и функция checkout, работающая с любым способом оплаты."""
from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        """Провести оплату на сумму amount."""


class CardPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Оплачено картой: {amount:.2f} ₽")


class CashPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Оплачено наличными: {amount:.2f} ₽")


class CryptoPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Оплачено криптовалютой: {amount:.2f} ₽")


def checkout(cart, method):
    """Работает с любым способом оплаты — полиморфизм."""
    total = sum(cart)
    method.pay(total)
    return total


if __name__ == "__main__":
    cart = [150.0, 299.90, 50]
    for method in (CardPayment(), CashPayment(), CryptoPayment()):
        checkout(cart, method)

    # экземпляр абстрактного класса создать нельзя
    try:
        PaymentMethod()
    except TypeError as error:
        print("Абстрактный класс не создаётся:", error)
