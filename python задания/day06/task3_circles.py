"""Задание 3: два списка учеников — кто ходит в оба кружка, кто только в один."""
football = ["Аня", "Боря", "Вика", "Гена"]
chess = ["Боря", "Гена", "Даша"]

both = set(football) & set(chess)      # пересечение
only_one = set(football) ^ set(chess)  # симметрическая разность

print("В оба кружка ходят:", ", ".join(sorted(both)))
print("Только в один:     ", ", ".join(sorted(only_one)))
