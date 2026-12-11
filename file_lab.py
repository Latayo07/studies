with open("notes.txt", "w") as f:   # w = запись, перезапись
    f.write("Как у тебя дела?\n")
with open("notes.txt", "w") as f:   # w = запись, перезапись
    f.write("Как у тебя настроение?\n")
with open("notes.txt", "a") as f:   # a = дописать в конец
    f.write("У меня тоже хорошо\n")
with open("notes.txt", encoding="utf-8") as f: 
    print(f.read())