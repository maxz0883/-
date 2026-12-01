"""Задание 1: палиндром ли фраза, без учёта регистра и пробелов."""
phrase = input("Фраза: ")

cleaned = "".join(phrase.lower().split())  # нижний регистр, без всех пробелов

if cleaned == cleaned[::-1]:
    print("Это палиндром")
else:
    print("Это не палиндром")
