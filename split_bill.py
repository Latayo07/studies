bill = float(input("Сколько вышел общий счет: "))
tip_percent = float(input("Сколько процент чаевых: "))
people = int(input("Сколько вас человек: "))
total = bill + (bill * tip_percent / 100)
per_person = total / people
print(f"В итоге каждый платит по {per_person:.2f}")