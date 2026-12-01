"""Задание 3: индекс массы тела (вес / рост²) с выводом категории."""
weight = float(input("Вес, кг: "))
height = float(input("Рост, м: "))

bmi = weight / height ** 2

if bmi < 18.5:
    category = "недостаточный вес"
elif bmi < 25:
    category = "норма"
elif bmi < 30:
    category = "избыточный вес"
else:
    category = "ожирение"

print(f"ИМТ = {bmi:.1f} — {category}")
