import requests
count = 0
try:
    Open_Library = requests.get("https://openlibrary.org/search.json?q=булгаков", timeout=5)
    data = Open_Library.json()
    for doc in data["docs"][:5]:       # срез: первые 5 элементов списка
        authors = ", ".join(doc.get("author_name", []))   # get спасает от KeyError
        print(doc["title"], authors)
except requests.RequestException:
    print("Сеть недоступна")
