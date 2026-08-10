def add(a, b):
    return a + b

def subtract(a, b):
    return a - b    

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def execute_operation(operation, a, b):
    operations = {
        'add': add,
        'subtract': subtract,
        'multiply': multiply,
        'divide': divide
    }
    
    if operation not in operations:
        raise ValueError(f"Invalid operation '{operation}'. Valid operations are: {', '.join(operations.keys())}.")
    
    return operations[operation](a, b)