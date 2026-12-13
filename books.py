import json

class Book:
    def __init__(self, book_id, title, author_book, year):
        self.id = book_id
        self.title = title
        self.author = author_book
        self.year = year
        self.read = False

    def mark(self):
        self.read = True

    def line(self):
        mark = "x" if self.read else " "
        return f"{self.id}. [{mark}] {self.title} - {self.author} ({self.year})"

    def to_dict(self):
        return {"id": self.id, "title": self.title, "author": self.author, "year": self.year, "read": self.read}

def book_from_dict(d):
    t = Book(d["id"], d["title"], d["author"], d["year"])
    t.read = d["read"]      # __init__ ставит False, а из файла может прийти True
    return t

def add_book(book, title, author_book, year, next_id):
    book.append(Book(next_id, title, author_book, year))      # был словарь — стал объект
    return next_id + 1

def show_books(book):
    if len(book) == 0:
        print("Книг нет")
        return
    for t in book:
        print(t.line())

def find_index(book, book_id):
    for idx in range(len(book)):
        if book[idx].id == book_id:
            return idx
    return None          # None = «ничего не нашли», специальное значение-пустота

def mark_read(book, book_id):
    idx = find_index(book, book_id)
    if idx is None:
        return False
    book[idx].mark()      # поведение у объекта, не у функции
    return True

def delete_book(book, book_id):
    idx = find_index(book, book_id)
    if idx is None:
        return False
    del book[idx]
    return True

def search_by_author(book, query):
    q = query.lower().strip()
    if q == "":
        return []
    else:
        return [b for b in book if q in b.author.lower()]

def stats_line(book):
    done = len([t for t in book if t.read])
    return f"Прочитано {done} книг из {len(book)}."

def save_books(book, path):
    text = json.dumps([t.to_dict() for t in book], ensure_ascii=False, indent=2)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

def load_books(path):
    try:
        with open(path, encoding="utf-8") as f:
            return [book_from_dict(d) for d in json.load(f)]
    except FileNotFoundError:
        return []


