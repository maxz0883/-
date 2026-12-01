"""Задание 4: расчёт стоимости поездки — расстояние, расход на 100 км, цена литра."""
distance = float(input("Расстояние, км: "))
per_100 = float(input("Расход топлива на 100 км, л: "))
price = float(input("Цена литра, ₽: "))

liters = distance / 100 * per_100
cost = liters * price

print(f"Топливо: {liters:.1f} л, стоимость поездки: {cost:.2f} ₽")
