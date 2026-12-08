def stats(numbers):
        maximum = numbers[0]
        minimum = numbers[0]
        for n in numbers:
            if n > maximum:
                maximum = n
            if n < minimum:
                minimum = n
        average = sum(numbers) / len(numbers)                
        return minimum, maximum, average

numbers = []
while True:
    number_or_stop = input("Введите число или 'стоп': ")
    if number_or_stop == "стоп":
        break
    else:
        numbers.append(int(number_or_stop))
if len(numbers) == 0:
    print("Нет данных — нечего считать")
else:
    mn, mx, avg = stats(numbers)
    print(f"min {mn}, max {mx}, average {avg}")
print(stats([10, 20]))