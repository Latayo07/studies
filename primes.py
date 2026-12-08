limit = int(input("Найти простые до: "))
for n in range(2, limit + 1):
    is_prime = True              # флаг: верим, пока не доказали обратное
    for d in range(2, n):
        if n % d == 0:
            is_prime = False
            break
    if is_prime:
        print(n)