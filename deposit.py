balance = float(input("Сколько начальный капитал: "))
target = float(input("Сколько планируете накопить: "))
percent = float(input("Сколько годовой процент: "))

if percent <= 0:
    print("Вы не достигните цели с тами процентом!")
    exit()

years = 0

while balance < target:
    balance = balance + (balance * percent / 100)
    years += 1

print(f"Вы достигните цели за {years} лет!")