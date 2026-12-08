a = [1, 2, 3, 4]
b = [3, 4, 5]
result = []
for i in a:
    if i not in result and i in b:
        result.append(i)
print(result)

a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a & b)
