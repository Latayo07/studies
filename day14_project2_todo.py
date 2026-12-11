import helpers

PATH = "tasks.json"
tasks = helpers.load_tasks(PATH)                          # старт: память из файла
next_id = max([t["id"] for t in tasks], default=0) + 1    # ловушка id!

while True:
    menu = input("1) добавить 2) показать все 3) отметить выполненной 4) удалить 5) выход:  ")
    if menu not in ("1", "2", "3", "4", "5"):
        print("Повтори попытку ввода!")
        continue
    elif menu == "5":
        helpers.save_tasks(tasks, PATH)                   # выход: память в файл
        print("Выход.", helpers.stats_line(tasks))
        break
    elif menu == "1":
        next_id = helpers.add_task(tasks, input("Введите дело: "), next_id)
    elif menu == "2":
        helpers.show_tasks(tasks)
    elif menu == "3":
        if helpers.mark_done(tasks, helpers.read_int("Номер дела: ")):
            print("Отмечено")
        else:
            print("Задача не найдена")
    elif menu == "4":
        if helpers.delete_task(tasks, helpers.read_int("Номер дела: ")):
            print("Удалено")
        else:
            print("Задача не найдена")