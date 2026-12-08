low = 1                      # диапазон 1..100, не 0..100
high = 100
guessed = False

while not guessed:           # помни урок bmi: bool не сравнивают с True
    mid = (low + high) // 2
    answer = input(f"{mid}? (больше/меньше/угадал): ").strip().lower()
    if answer == "больше":
        low = mid + 1        # mid и ниже — отброшены
    elif answer == "меньше":
        high = mid - 1       # mid и выше — отброшены
    elif answer == "угадал":
        guessed = True
    else:
        print("Не понял ответ, повтори.")   # опечатка не должна завершать игру