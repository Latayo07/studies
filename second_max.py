numbers = []
for i in range(3):
    numbers.append(int(input("Введите число: ")))
max1 = numbers[0]
max2 = numbers[0]
for n in numbers:
    if n > max1:
        max2 = max1
        max1 = n
    elif n > max2:
        max2 = n
print(max2)