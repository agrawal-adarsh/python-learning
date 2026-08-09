a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

operation = input("Enter operation (Addition, Subtraction, Multiplication, Division, Floor Division, Modulus, Power): ")


if operation == "Addition":
    print(a + b)
elif operation == "Subtraction":
    print(a - b)
elif operation == "Multiplication":
    print(a * b)
elif operation == "Division":
    print(a / b)
elif operation == "Floor Division":
    print(a // b)
elif operation == "Modulus":
    print(a % b)
elif operation == "Power":
    print(a ** b)
else:
    print("Invalid operation")