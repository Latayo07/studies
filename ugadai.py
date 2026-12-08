import random

attempts = 0
complexity = int(input("Выбери сложность (1, 2, 3): "))

if complexity == 1:
    limit = 50
elif complexity == 2:
    limit = 100
elif complexity == 3:
    limit = 1000
else:
    print("Такой сложности нет!")
    exit()

secret = random.randint(1, limit)
print(f"Я загадал число от 1 до {limit}. Угадай!")

while True:
    guess = int(input("Твой вариант: "))

    if guess < 1 or guess > limit:
            print("Ты ввел число вне лимита!! Попробуй еще раз.")
            continue
    
    attempts += 1
    
    if guess < secret:
        print("Больше!")
    elif guess > secret:
        print("Меньше!")
    else:
        print(f"Поздравляю, ты угадал число с {attempts} попытки!")
        break