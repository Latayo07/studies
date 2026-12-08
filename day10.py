user = {"name": "Анна", "age": 20}    # ключ → значение
print(user["name"])                   # Анна — по КЛЮЧУ, не по индексу
user["group"] = "ИС-21"               # добавить или изменить
print(user.get("phone", "нет"))       # нет ключа → дефолт, без падения
# user["phone"]                       # KeyError! прямой доступ к несуществующему
print("name" in user)                 # True — in проверяет КЛЮЧИ
for key, value in user.items():       # пары — идиоматичный обход
    print(key, value)
print(list(user.keys()), list(user.values()))