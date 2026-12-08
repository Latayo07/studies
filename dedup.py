list1 = []
list2 = []
for i in range(5):
    list1.append(int(input("Введите число: ")))
for x in list1:
    if x not in list2:
        list2.append(x)
print(list2)


list1 = []
for i in range(5):
    list1.append(int(input("Введите число: ")))
print(list(set(list1)))