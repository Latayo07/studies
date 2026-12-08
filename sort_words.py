words = input("Введите слова: ").split()
print(sorted(words, key=len))          

freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1       

top = sorted(freq.items(), key=lambda p: p[1], reverse=True)
print(top)                             