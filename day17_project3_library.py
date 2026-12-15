import books
import helpers
import net_books

PATH = "books.json"
book = books.load_books(PATH)
next_id = max([t.id for t in book], default=0) + 1

while True:
    menu = input("1) добавить 2) показать все 3) отметить прочитанной 4) удалить 5) поиск по автору 6) выход 7) добавить книгу из интернета: ")
    if menu not in ("1", "2", "3", "4", "5", "6", "7"):
        print("Повтори попытку ввода!")
        continue

    elif menu == "6":
            books.save_books(book, PATH)                   # выход: память в файл
            print("Выход.", books.stats_line(book))
            break
    
    elif menu == "1":
        next_id = books.add_book(
            book, 
            title = input("Введите название книги: "), 
            author_book = input("Введите автора: "), 
            year = helpers.read_int("Введите год написания книги: "), 
            next_id = next_id
        )

    elif menu == "2":
        books.show_books(book)

    elif menu == "3":
            if books.mark_read(book, helpers.read_int("Номер книги: ")):
                print("Отмечено")
            else:
                print("Книга не найдена")

    elif menu == "4":
        if books.delete_book(book, helpers.read_int("Номер книги: ")):
            print("Удалено")
        else:
            print("Книга не найдена")

    elif menu == "5":
        query = input("Введите автора или часть имени: ")
        found = books.search_by_author(book, query)
        if len(found) == 0:
            print("Ничего не найдено")
        else:
            for b in found:
                print(b.line())

    elif menu == "7":
        found = net_books.search_online(input("Запрос к Open Library: "))
        if len(found) == 0:
            print("Ничего не найдено")
        else:
            for i, doc in enumerate(found, start=1):
                print(f"{i}. {doc['title']} — {', '.join(doc.get('author_name', []))}")
            choice = helpers.read_int("Номер книги для добавления: ")
            if 1 <= choice <= len(found):
                obj = net_books.book_from_doc(found[choice - 1], next_id)
                book.append(obj)
                next_id += 1
                print("Добавлено:", obj.line())
            else:
                print("Нет такого номера")