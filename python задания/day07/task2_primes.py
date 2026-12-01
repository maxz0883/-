"""Задание 2: is_prime(n) и primes_up_to(n), вторая функция использует первую."""


def is_prime(n):
    """True, если n — простое число."""
    if n < 2:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True


def primes_up_to(limit):
    """Список простых чисел до limit включительно."""
    result = []
    for candidate in range(2, limit + 1):
        if is_prime(candidate):
            result.append(candidate)
    return result


if __name__ == "__main__":
    print("Простые до 50:", primes_up_to(50))
    print("is_prime(97) =", is_prime(97), "| is_prime(100) =", is_prime(100))
