import requests

r = requests.get("https://api.github.com/users/Latayo07", timeout=5)
print(r.status_code)          # 200 = успех, 404 = не найдено
data = r.json()               # JSON ответа → словарь (знакомый json, только из сети)
print(data["login"], data["public_repos"])