from functools import reduce

# ======================
# Задача 1
# ======================
subtract = lambda x, y: x - y
modulo = lambda x, y: x % y
power = lambda x, y: x ** y
is_positive = lambda x: x > 0

print("--- Задача 1 ---")
print(f"10 - 3 = {subtract(10, 3)}")
print(f"10 % 3 = {modulo(10, 3)}")
print(f"2 ** 10 = {power(2, 10)}")
print(f"5 положительное? {is_positive(5)}")
print(f"-1 положительное? {is_positive(-1)}")

# ======================
# Задача 2
# ======================
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squares = list(map(lambda x: x ** 2, numbers))
odds = list(filter(lambda x: x % 2 != 0, numbers))
multiples_of_3 = list(filter(lambda x: x % 3 == 0, numbers))
strings = list(map(lambda x: str(x), numbers))
cubes_of_even = list(map(lambda x: x ** 3, filter(lambda x: x % 2 == 0, numbers)))

print("\n--- Задача 2 ---")
print(f"Квадраты: {squares}")
print(f"Нечетные: {odds}")
print(f"Кратные 3: {multiples_of_3}")
print(f"Строки: {strings}")
print(f"Кубы четных: {cubes_of_even}")

# ======================
# Задача 3
# ======================
product = reduce(lambda x, y: x * y, numbers)
minimum = reduce(lambda x, y: x if x < y else y, numbers)
word_list = ["lambda", "map", "filter", "reduce"]
concatenated = reduce(lambda x, y: x + " " + y, word_list)
n = 5
factorial = reduce(lambda x, y: x * y, range(1, n + 1))

print("\n--- Задача 3 ---")
print(f"Произведение чисел: {product}")
print(f"Минимальное число: {minimum}")
print(f"Объединенная строка: {concatenated}")
print(f"Факториал {n}: {factorial}")

# ======================
# Задача 4
# ======================
data = [9, -14, 4, -5, 2, -6, 7]

res1 = sum([x**2 for x in data if x > 0])
res2 = sum(map(lambda x: x**2, filter(lambda x: x > 0, data)))
res3 = 0
for x in data:
    if x > 0:
        res3 += x**2

print("\n--- Задача 4 ---")
print(f"Генератор списка: {res1}")
print(f"map/filter:       {res2}")
print(f"Цикл:             {res3}")