a = int(input())
first = a // 100
second = (a // 10) % 10
third = a % 10
bill = first + second + third
print(bill)