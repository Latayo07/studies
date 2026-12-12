def to_dict(self):                   # объект → словарь (для json)
    return {"id": self.id, "title": self.title, "done": self.done}

def task_from_dict(d):                   # словарь → объект (из json)
    t = Task(d["id"], d["title"])
    t.done = d["done"]
    return t