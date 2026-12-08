points = int(input("Сколько у тебя баллов за тест: "))
if points < 0 or points > 100:
    print("Неверный балл")
elif points >= 90:
    print("5!")
elif points >= 75:
    print("4")
elif points >= 60:
    print("3")
else:
    print("2")