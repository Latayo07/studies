text = input("Введите число (можно с запятой): ")
number = float(text.replace(",", "."))   # запятая → точка, потом float
print(number * 2)