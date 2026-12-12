import json

class Task:
    def __init__(self, task_id, title):
        self.id = task_id
        self.title = title
        self.done = False

    def mark(self):
        self.done = True

    def line(self):
        mark = "x" if self.done else " "
        return f"{self.id}. [{mark}] {self.title}"

    def to_dict(self):                      # мост объект → словарь для JSON
        return {"id": self.id, "title": self.title, "done": self.done}

def task_from_dict(d):
    t = Task(d["id"], d["title"])
    t.done = d["done"]      # __init__ ставит False, а из файла может прийти True
    return t

def find_index(tasks, task_id):
    for idx in range(len(tasks)):
        if tasks[idx].id == task_id:
            return idx
    return None          # None = «ничего не нашли», специальное значение-пустота

def mark_done(tasks, task_id):
    idx = find_index(tasks, task_id)
    if idx is None:
        return False
    tasks[idx].mark()      # поведение у объекта, не у функции
    return True

def delete_task(tasks, task_id):
    idx = find_index(tasks, task_id)
    if idx is None:
        return False
    del tasks[idx]
    return True

def add_task(tasks, title, next_id):
    tasks.append(Task(next_id, title))      # был словарь — стал объект
    return next_id + 1

def show_tasks(tasks):
    if len(tasks) == 0:
        print("Задач нет")
        return
    for t in tasks:
        print(t.line())                     # представление теперь у объекта

def stats_line(tasks):
    done = len([t for t in tasks if t.done])
    return f"Выполнено: {done} из {len(tasks)} задач."

def save_tasks(tasks, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump([t.to_dict() for t in tasks], f, ensure_ascii=False, indent=2)

def load_tasks(path):
    try:
        with open(path, encoding="utf-8") as f:
            return [task_from_dict(d) for d in json.load(f)]
    except FileNotFoundError:
        return []
    
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Это не число")