"""Задание 2: телефонная книжка на словаре — добавить, найти, удалить, показать всех."""
contacts = {}

while True:
    command = input("Команда (add/find/del/show/exit): ").strip()

    if command == "add":
        name = input("Имя: ")
        contacts[name] = input("Телефон: ")
        print("Сохранено")

    elif command == "find":
        name = input("Имя: ")
        print(contacts.get(name, "Не найдено"))

    elif command == "del":
        name = input("Имя: ")
        if name in contacts:
            del contacts[name]
            print("Удалено")
        else:
            print("Не найдено")

    elif command == "show":
        if not contacts:
            print("Справочник пуст")
        for name, phone in contacts.items():
            print(name, "→", phone)

    elif command == "exit":
        print("Пока!")
        break

    else:
        print("Неизвестная команда")
