second = int(input())
hours = second // 3600
minutes = (second - 3600 * hours) // 60
second = second - ((3600 * hours) + (60 * minutes))
print(f"{hours} ч {minutes} мин {second} сек")