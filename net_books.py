import requests
import books

def search_online(query):
    try:
        r = requests.get("https://openlibrary.org/search.json", params={"q": query}, timeout=5)
        print(r.status_code)
        if r.status_code == 200:
            return r.json()["docs"][:5]
        print("Неожиданный ответ сервера:", r.status_code)
        return []
    except requests.RequestException as e:
        print("Ошибка запроса:", e)
        return []

def book_from_doc(doc, next_id):
    title = doc["title"]
    author = ", ".join(doc.get("author_name", ["неизвестен"]))
    year = doc.get("first_publish_year", 0)      # 0 = год неизвестен
    return books.Book(next_id, title, author, year)