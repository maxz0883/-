"""Задание 4: из «иванов иван иванович» сделать «Иванов И. И.»."""
full_name = input("ФИО строчными буквами: ")
parts = full_name.split()

last_name = parts[0].capitalize()

initials = ""
for part in parts[1:]:
    initials += part[0].upper() + ". "

print(f"{last_name} {initials.strip()}")
