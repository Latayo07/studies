text = input("Введите слово: ")
result = ""
for char in text:
    result = char + result
print(result)



print(text[::-1])