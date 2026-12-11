def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Это не число")

print(read_int("Введите число: "))