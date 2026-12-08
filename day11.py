def greet(name):               # def = создать деталь с именем
    return f"Привет, {name}!"  # return = отдать результат наружу

message = greet("Анна")        # вызов: деталь работает и отдаёт
print(message)

def average(numbers):          # принимает список
    return sum(numbers) / len(numbers)

n = int(input())
def is_even(n):
    return n % 2 == 0
a = is_even(n)          # return отдаёт и bool тоже
print(a)