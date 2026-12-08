# helpers.py
def is_prime(n): ...
def stats(numbers): ...

if __name__ == "__main__":          # тестовый код — только при прямом запуске
    print(stats([1, 2, 3]))

# main.py
import helpers
print(helpers.is_prime(7))          # True