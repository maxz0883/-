"""Задание 2: конвертер температуры °C → °F по формуле F = C × 9/5 + 32."""
celsius = float(input("Температура, °C: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius:.1f} °C = {fahrenheit:.1f} °F")
