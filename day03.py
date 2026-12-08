age = int(input("Возраст: "))

if age >= 18:
    print("Доступ открыт")
elif age >= 14:
    print("Только с родителями")
else:
    print("Доступ закрыт")