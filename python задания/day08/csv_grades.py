"""Задание 3: прочитать CSV с оценками (csv.DictReader) и записать CSV со средним баллом."""
import csv
from pathlib import Path

SAMPLE = Path("grades.csv")
RESULT = Path("grades_avg.csv")

# создаём пример, если файла ещё нет
if not SAMPLE.exists():
    with SAMPLE.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "math", "physics", "literature"])
        writer.writerow(["Иван", 4, 5, 3])
        writer.writerow(["Аня", 5, 5, 5])
        writer.writerow(["Боря", 3, 4, 3])

with SAMPLE.open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

with RESULT.open("w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "average"])
    for row in rows:
        grades = []
        for subject, grade in row.items():
            if subject != "name":
                grades.append(int(grade))
        writer.writerow([row["name"], round(sum(grades) / len(grades), 2)])

print("Готово, содержимое", RESULT, ":")
for line in RESULT.read_text(encoding="utf-8").splitlines():
    print(line)
