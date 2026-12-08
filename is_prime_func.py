def is_prime(n):
    for d in range(2, n):
        if n % d == 0:
            return False     # нашли делитель — ответ готов, выход немедленно
    return True              # цикл кончился, делителей нет — простое

limit = int(input("Найти простые до: "))

for n in range(2, limit + 1):
    if is_prime(n):
        print(n)