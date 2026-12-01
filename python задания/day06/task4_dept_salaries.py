"""Задание 4: средняя зарплата по отделам через defaultdict(list)."""
from collections import defaultdict

employees = [
    {"name": "Иван", "dept": "IT", "salary": 120000},
    {"name": "Аня", "dept": "IT", "salary": 140000},
    {"name": "Оля", "dept": "HR", "salary": 90000},
    {"name": "Боря", "dept": "HR", "salary": 95000},
    {"name": "Вера", "dept": "Продажи", "salary": 100000},
]

salaries_by_dept = defaultdict(list)
for employee in employees:
    salaries_by_dept[employee["dept"]].append(employee["salary"])

for dept, salaries in salaries_by_dept.items():
    print(f"{dept}: средняя зарплата {sum(salaries) / len(salaries):.0f} ₽")
