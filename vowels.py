text = input("Введите слово: ")
count = 0
for char in text:
    if char.lower() in "аеёиоуыэюя":
        count += 1
print(count)