study_journal = {}

while True:
    menu = input("1) добавить, 2) показать средний балл, 3) стоп: ")
    if menu not in ("1", "2", "3"):
        print("Неверный ввод!")
        continue
    elif menu == "3":
        print("Стоп")
        break
    elif menu == "1":
        name = input("Введите имя: ")
        grades = []
        for i in range(3):
            grades.append(int(input("Введите оценки: ")))
        study_journal[name] = grades 
    elif menu == "2":
        for name, grades in study_journal.items():
            average = sum(grades) / len(grades)
            print(f"{name}: {average:.2f}")
