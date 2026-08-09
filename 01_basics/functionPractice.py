def add(a,b):
    return a + b

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Sum of", a, "and", b, "is:", add(a,b))

def largest_number(a,b):
    if a > b:
        return a
    else:
        return b

print("Largest number between", a, "and", b, "is:", largest_number(a,b))

def factorialRecursive(n):
    if n == 0:
        return 1
    else:
        return n * factorialRecursive(n-1)

def factorialIterative(n):
    result = 1
    for i in range(1, int(n) + 1):
        result *= i
    return result

print("Factorial of", a, "is:", factorialRecursive(a))
print("Factorial of", a, "is:", factorialIterative(a))

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n) // 2 + 1):
        if n % i == 0:
            return False
    return True

print(a, "is prime:", is_prime(a))
print(b, "is prime:", is_prime(b))

def calculate(a,b):

    return (
        a+b,
        a-b,
        a*b,
        a/b
    )

add,sub,mul,div = calculate(10,5)

