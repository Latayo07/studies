def greet(name, greeting="Привет", punct="!"):
    return f"{greeting}, {name}{punct}"
print(greet("Анна"))
print(greet("Анна", "Хей"))
print(greet("Анна", punct="?"))