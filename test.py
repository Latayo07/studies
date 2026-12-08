lst = []
def h(lst):
    lst = lst + [9]     # переклеивание, НЕ мутация
nums = [1]
h(nums)
print(nums)
print(h(lst))