words = input("Введите слова: ").split()

lengths = {w: len(w) for w in words}                 # (a) слово → длина
print(lengths)

freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1                     # частоты — знакомый аккумулятор
repeats = {w: c for w, c in freq.items() if c > 1}   # (b) фильтр по ЧАСТОТЕ
print(repeats)