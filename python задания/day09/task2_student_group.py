"""Задание 2: классы Student и Group — оценки, средний балл, лучший студент."""


class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        """Средний балл; без оценок — 0."""
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)


class Group:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def best(self):
        """Студент с самым высоким средним баллом или None."""
        if not self.students:
            return None
        return max(self.students, key=lambda s: s.average())


if __name__ == "__main__":
    group = Group()

    anna = Student("Аня")
    anna.add_grade(5)
    anna.add_grade(4)
    anna.add_grade(5)

    boris = Student("Боря")
    boris.add_grade(3)
    boris.add_grade(4)

    group.add_student(anna)
    group.add_student(boris)

    best = group.best()
    print("Лучший студент:", best.name, "— средний балл", best.average())
