"""Задание 5: консольный список покупок — команды add, del, show, exit."""
items = []

while True:
    command = input("Команда (add/del/show/exit): ").strip()

    if command == "add":
        item = input("Что купить: ")
        items.append(item)
        print("Добавлено:", item)

    elif command == "del":
        name = input("Что удалить: ")
        if name in items:
            items.remove(name)
            print("Удалено:", name)
        else:
            print("Нет такого в списке")

    elif command == "show":
        if not items:
            print("Список пуст")
        for number, item in enumerate(items, start=1):
            print(f"{number}. {item}")

    elif command == "exit":
        print("Пока!")
        break

    else:
        print("Неизвестная команда")
