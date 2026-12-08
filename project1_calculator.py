count = 0
while True:
    menu = input("1) + 2) - 3) x 4) / 5) // 6) % 7) ** 0) выход:  ")
    if menu not in ("1", "2", "3", "4", "5", "6", "7", "0"):
        print("Повтори попытку ввода!")
        continue
    elif menu == "0":
        print(f"Выход. Количество операций: {count}")
        break
    else:
        a, b = float(input("Введите первое число: ")), float(input("Введите второе число: "))
        if menu in ("4", "5", "6") and b == 0:
            print("На ноль делить нельзя!")
            continue
        if menu == "1":
            print(f"{a} + {b} = {a + b}")
        elif menu == "2":
            print(f"{a} - {b} = {a - b}")
        elif menu == "3":
            print(f"{a} x {b} = {a * b}")
        elif menu == "4":
            print(f"{a} / {b} = {a / b}")
        elif menu == "5":
            print(f"{a} // {b} = {a // b}")
        elif menu == "6":
            print(f"{a} % {b} = {a % b}")
        else:
            print(f"{a} ** {b} = {a ** b}")
        count += 1
