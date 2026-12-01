"""Задание 2: минимум 10 тестов для BankAccount — пополнение, снятие, исключения, история."""
import pytest

from models import BankAccount


@pytest.fixture
def account():
    return BankAccount("Иван", 1000)


def test_initial_balance(account):
    assert account.balance == 1000


def test_owner_stored(account):
    assert account.owner == "Иван"


def test_deposit_increases_balance(account):
    account.deposit(500)
    assert account.balance == 1500


def test_deposit_zero_raises(account):
    with pytest.raises(ValueError):
        account.deposit(0)


def test_deposit_negative_raises(account):
    with pytest.raises(ValueError):
        account.deposit(-100)


def test_withdraw_decreases_balance(account):
    account.withdraw(400)
    assert account.balance == 600


def test_withdraw_more_than_balance_raises(account):
    with pytest.raises(ValueError):
        account.withdraw(2000)


def test_withdraw_to_zero_is_ok(account):
    account.withdraw(1000)
    assert account.balance == 0


def test_history_records_operations(account):
    account.deposit(500)
    account.withdraw(200)
    assert account.history == [("deposit", 500), ("withdraw", 200)]


def test_history_of_new_account_is_empty(account):
    assert account.history == []


def test_balance_is_read_only(account):
    with pytest.raises(AttributeError):
        account.balance = 9999


def test_many_operations_accumulate(account):
    for amount in (100, 200, 300):
        account.deposit(amount)
    account.withdraw(50)
    assert account.balance == 1550
