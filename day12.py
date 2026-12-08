def greet(name, greeting="Привет"):    # greeting — аргумент по умолчанию
    return f"{greeting}, {name}!"

print(greet("Анна"))                   # Привет, Анна!
print(greet("Анна", "Здравствуй"))     # позиционный аргумент
print(greet("Анна", greeting="Хей"))   # именованный — порядок не важен

# Область видимости: присваивание внутри создаёт СВОЮ переменную
x = 10
def f():
    x = 99          # локальная, своя комната
    return x
print(f(), x)       # 99 10 — глобальная не тронута

# Но мутация переданного объекта ВИДНА снаружи — таблички!
def add_item(lst):
    lst.append(1)
nums = []
add_item(nums)
print(nums)         # [1]

# sorted с ключом: «чем мерить при сравнении»
words = ["кот", "рыба", "пёс"]
print(sorted(words, key=len))                    # по длине
pairs = [("кот", 3), ("пёс", 2)]
print(sorted(pairs, key=lambda p: p[1], reverse=True))   # по частоте, убывание