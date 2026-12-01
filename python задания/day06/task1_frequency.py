"""Задание 1: частотный словарь — топ-5 слов текста.

Без учёта регистра и знаков препинания. Сначала руками (dict), потом через Counter.
"""
from collections import Counter

text = input("Введите текст: ")
words = text.lower().split()

# убираем знаки препинания по краям слов
clean = []
for word in words:
    word = word.strip(",.!?;:\"'()[]«»—…-")
    if word:
        clean.append(word)

# 1. Руками: словарь со счётчиками
counts = {}
for word in clean:
    counts[word] = counts.get(word, 0) + 1

top_manual = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:5]

# 2. Через Counter
top_counter = Counter(clean).most_common(5)

print("Топ-5 руками:         ", top_manual)
print("Топ-5 через Counter:  ", top_counter)
