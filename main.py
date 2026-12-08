import helpers

print(helpers.is_prime(7), helpers.is_prime(10))
print(helpers.stats([1, 2, 3, 4, 5]))

freq = {"кот": 3, "рыба": 2, "пёс": 1}
print(helpers.top_word(freq))