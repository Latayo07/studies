height = float(input("Сколько у тебя рост: "))
weight = float(input("Сколько у тебя вес: "))
body_mass_index = weight / (height ** 2)
is_norm = 18.5 <= body_mass_index <= 25
if is_norm:
    print(f"{body_mass_index:.2f}, Норма!")
else:
    print(f"Вне нормы!")