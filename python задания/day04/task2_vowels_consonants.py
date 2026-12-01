"""Задание 2: посчитать гласные и согласные во введённом тексте."""
VOWELS = "аеёиоуыэюяaeiouy"
CONSONANTS = "бвгджзйклмнпрстфхцчшщbcdfghjklmnpqrstvwxz"

text = input("Текст: ").lower()

vowels = 0
consonants = 0
for char in text:
    if char in VOWELS:
        vowels += 1
    elif char in CONSONANTS:
        consonants += 1

print(f"Гласных: {vowels}, согласных: {consonants}")
