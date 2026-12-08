numbers = 10
def f():
    numbers = 20
    return numbers
print(f(), numbers)


def add_number(numbers):
    numbers.append(10)
nums = []
add_number(nums)
print(nums)


def add_number(numbers):
    numbers = numbers + [10]
nums = [1]
add_number(nums)
print(nums)

def add_number(numbers):
    numbers += [10]
nums = [1]
add_number(nums)
print(nums)
