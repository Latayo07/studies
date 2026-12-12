class Task:                              # чертёж детали
    def __init__(self, task_id, title):  # конструктор: вызывается при создании
        self.id = task_id                # атрибуты — данные ЭТОГО объекта
        self.title = title
        self.done = False

    def mark(self):                      # метод — поведение ЭТОГО объекта
        self.done = True

    def line(self):                      # метод может возвращать значение
        mark = "x" if self.done else " "
        return f"{self.id}. [{mark}] {self.title}"

t = Task(1, "Купить хлеб")   # создание объекта: __init__ работает сам
t.mark()                      # вызов метода: Python подставляет self = t
print(t.line())               # 1. [x] Купить хлеб
print(t.title)                # атрибут через точку, не через ключ