words = input("Введите текст: ").split()
unique = set(words)
print(f"'{unique}' > {len(unique)}")