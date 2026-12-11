# with закрывает файл сам, даже если внутри упадёт ошибка
with open("notes.txt", "w", encoding="utf-8") as f:   # w = запись, перезапись
    f.write("привет\n")
with open("notes.txt", "a", encoding="utf-8") as f:   # a = дописать в конец
    f.write("ещё\n")
with open("notes.txt", encoding="utf-8") as f:        # без режима = чтение
    print(f.read())

# JSON: словарь/список ↔ текст файла
import json
with open("tasks.json", "w", encoding="utf-8") as f:
    json.dump(tasks, f, ensure_ascii=False, indent=2)  # задачи → файл
with open("tasks.json", encoding="utf-8") as f:
    tasks = json.load(f)                                # файл → задачи

# Исключения: ловим кривой ввод
try:
    n = int(input("Число: "))
except ValueError:
    print("Это не число, попробуй ещё")