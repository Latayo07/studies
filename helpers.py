def is_prime(n):
    for d in range(2, n):
        if n % d == 0:
            return False
    return True

def stats(numbers):
    maximum = numbers[0]
    minimum = numbers[0]
    for n in numbers:
        if n > maximum:
            maximum = n
        if n < minimum:
            minimum = n
    average = sum(numbers) / len(numbers)
    return minimum, maximum, average

def top_word(freq):
    best_word = ""
    best_count = 0
    for word, count in freq.items():
        if count > best_count:
            best_count = count
            best_word = word
    return best_word, best_count

if __name__ == "__main__":
    print("Тест helpers:", stats([1, 2, 3]))