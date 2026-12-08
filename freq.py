words = input("Введите слова: ")
freq = {}
for w in words.split():
    freq[w] = freq.get(w, 0) + 1   # нет ключа → 0; есть → текущее; +1; записали
print(freq)

best_word = ""
best_count = 0
for words, count in freq.items():
    if count > best_count:
        best_count = count     # пара двигается вместе,
        best_word = words       # как max2/max1 в second_max
print(f"Чаще всего: {best_word} ({best_count} раз)")