phonebook = {}
while True:
    menu = input("добавить, найти, удалить, показать всех, выход:  ").strip().lower()
    if menu not in ("добавить", "найти", "удалить", "показать всех", "выход"):
        print("Повтори попытку ввода!")
        continue
    elif menu == "выход":
        print("Выход.")
        break
    elif menu == "добавить":
        name = input("Введите имя: ")
        number = input("Введите номер телефона: ")
        phonebook[name] = number
    elif menu == "найти":
        name = input("Введите нужное имя: ")
        print(phonebook.get(name, "Не найдено"))
    elif menu == "удалить":
        name = input("Введите нужное имя: ")
        if name in phonebook:
            del phonebook[name]
            print("Удалено")
        else:
            print("Не найдено")
    elif menu == "показать всех":
        if len(phonebook) == 0:
            print("Книга пуста")
            continue
        else:
            for name, number in phonebook.items():
                print(f"{name}: {number}")