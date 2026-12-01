"""Задание 5: «Угадай число» с лимитом в 7 попыток и предложением сыграть ещё раз."""
import random

ATTEMPT_LIMIT = 7

while True:
    secret = random.randint(1, 100)
    attempts = 0
    won = False
    print(f"\nЯ загадал число от 1 до 100. У вас {ATTEMPT_LIMIT} попыток.")

    while attempts < ATTEMPT_LIMIT:
        guess = int(input("Ваш вариант: "))
        attempts += 1
        if guess < secret:
            print("Больше")
        elif guess > secret:
            print("Меньше")
        else:
            won = True
            break

    if won:
        print(f"Угадали за {attempts} попыток!")
    else:
        print(f"Попытки закончились. Я загадал {secret}.")

    again = input("Сыграть ещё раз? (да/нет): ").strip().lower()
    if again != "да":
        print("Спасибо за игру!")
        break
