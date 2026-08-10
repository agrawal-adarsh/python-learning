from functools import reduce

numbers = [1, 2, 3, 4, 5]

result =map(lambda x: x * 10, numbers)

print(result)
print(list(result))

numbers = [10, 15, 20, 25, 30, 35]

result = filter(lambda x: x % 10 == 0, numbers)
print(result)
print(list(result))

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda x, y: x * y, numbers)

print(result)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = filter(lambda x: x % 2 == 0, numbers)
squared = map(lambda x: x ** 2, even_numbers)
result = reduce(lambda x, y: x + y, squared)
# lazy processing, the result will be calculated only when we call list() or print() on it
print(result)
