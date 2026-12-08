age = int(input("Сколько тебе лет: "))
ticket = input("У тебя есть билет? (да/нет) ")
if age >= 18 and ticket.strip().lower() == "да":
    print("Проходи!")
else:
    print("Не пущу")