"""Задание 5: проверка пароля — не менее 8 символов, цифра, заглавная и строчная."""
password = input("Пароль: ")

problems = []
if len(password) < 8:
    problems.append("менее 8 символов")
if not any(char.isdigit() for char in password):
    problems.append("нет цифры")
if not any(char.isupper() for char in password):
    problems.append("нет заглавной буквы")
if not any(char.islower() for char in password):
    problems.append("нет строчной буквы")

if problems:
    print("Пароль слабый, не хватает:", "; ".join(problems))
else:
    print("Пароль надёжный")
