normal_list = []
reverse_list = []
for i in range(3):
    normal_list.append(int(input("Введите число: ")))
while len(normal_list) > 0:
    reverse_list.append(normal_list.pop())
print(reverse_list)