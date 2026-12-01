"""Задание 3 (TDD): функция slugify — тесты в test_slugify.py написаны раньше кода."""

TRANSLIT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e",
    "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "h", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch",
    "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
}


def slugify(text: str) -> str:
    """«Привет, Мир!» → "privet-mir" (кириллица → латиница, знаки → дефис)."""
    pieces = []
    for char in text.lower():
        if char in TRANSLIT:
            pieces.append(TRANSLIT[char])
        elif char.isascii() and char.isalnum():
            pieces.append(char)  # латиница и цифры остаются как есть
        else:
            pieces.append("-")   # пробелы, запятые, восклицания → дефис

    slug = "".join(pieces)
    while "--" in slug:          # схлопываем подряд идущие дефисы
        slug = slug.replace("--", "-")
    return slug.strip("-")
