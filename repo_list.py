import requests

try:
    r = requests.get("https://api.github.com/users/Latayo07/repos", timeout=5)
    data = r.json()                      # СПИСОК словарей-репозиториев
    if len(data) == 0:
        print("Публичных репозиториев нет")
    for repo in data:
        if repo["language"] == "Python":
            print(repo["name"], repo["stargazers_count"], repo["language"])
except requests.RequestException:
    print("Сеть недоступна")