a, b, c = int(input()), int(input()), int(input())
maximum = 0
if a >= b and a >= c:
    maximum = a
elif b >= a and b >= c:
    maximum = b
else:
    maximum = c
print(maximum)