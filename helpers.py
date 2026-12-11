import json

def is_prime(n):
    for d in range(2, n):
        if n % d == 0:
            return False
    return True

def stats(numbers):
    maximum = numbers[0]
    minimum = numbers[0]
    for n in numbers:
        if n > maximum:
            maximum = n
        if n < minimum:
            minimum = n
    average = sum(numbers) / len(numbers)
    return minimum, maximum, average

def top_word(freq):
    best_word = ""
    best_count = 0
    for word, count in freq.items():
        if count > best_count:
            best_count = count
            best_word = word
    return best_word, best_count

if __name__ == "__main__":
    print("Тест helpers:", stats([1, 2, 3]))

def find_index(tasks, task_id):
    for idx in range(len(tasks)):
        if tasks[idx]["id"] == task_id:
            return idx
    return None          # None = «ничего не нашли», специальное значение-пустота

def mark_done(tasks, task_id):
    idx = find_index(tasks, task_id)
    if idx is None:
        return False
    tasks[idx]["done"] = True     # правка на месте — main увидит через свою табличку
    return True

def delete_task(tasks, task_id):
    idx = find_index(tasks, task_id)
    if idx is None:
        return False
    del tasks[idx]
    return True

def add_task(tasks, title, next_id):
    task = {"id": next_id, "title": title, "done": False}
    tasks.append(task)
    next_id += 1
    return next_id

def show_tasks(tasks):
    if len(tasks) == 0:
        print("Задач нет")
        return
    for t in tasks:          # t по очереди = каждый элемент списка
        print(f"{t['id']}. [{'x' if t['done'] else ' '}] {t['title']}")

def stats_line(tasks):
    return f"Выполнено: {len([t for t in tasks if t["done"]])} из {len(tasks)} задач."

def save_tasks(tasks, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def load_tasks(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)   # ВЕРНУТЬ, а не положить в локальную переменную
    except FileNotFoundError:
        return []                 # первый запуск: памяти нет, список пуст

def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Это не число")