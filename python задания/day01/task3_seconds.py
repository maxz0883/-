"""Задание 3: из числа секунд вывести часы, минуты и секунды (подсказка: // и %)."""
total = int(input("Сколько секунд: "))

hours = total // 3600        # целые часы
minutes = total % 3600 // 60 # остаток минут
seconds = total % 60         # остаток секунд

print(f"{total} с = {hours} ч {minutes} мин {seconds} с")
