"""Задание 3: шифр Цезаря — сдвиг букв на N позиций, шифрование и расшифровка."""
ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

shift = int(input("Сдвиг: "))
text = input("Текст: ")

encrypted = ""
for char in text:
    lower = char.lower()
    if lower in ALPHABET:
        new = ALPHABET[(ALPHABET.index(lower) + shift) % len(ALPHABET)]
        encrypted += new.upper() if char.isupper() else new
    else:
        encrypted += char  # пробелы, знаки, цифры не трогаем

decrypted = ""
for char in encrypted:
    lower = char.lower()
    if lower in ALPHABET:
        new = ALPHABET[(ALPHABET.index(lower) - shift) % len(ALPHABET)]
        decrypted += new.upper() if char.isupper() else new
    else:
        decrypted += char

print("Зашифровано:", encrypted)
print("Расшифровано обратно:", decrypted)
