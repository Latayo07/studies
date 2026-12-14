import requests

try:
    r = requests.get("https://api.github.com/users/dfgdfgdfgfdgfdgdfgd", timeout=5)
    print(r.status_code)
    if r.status_code == 200:
        data = r.json()
        print(data["login"], data["public_repos"], data["created_at"])
    elif r.status_code == 404:
        print("Пользователь не найден")
    else:
        print("Неожиданный ответ сервера:", r.status_code)
except requests.RequestException:
    print("Сеть недоступна")