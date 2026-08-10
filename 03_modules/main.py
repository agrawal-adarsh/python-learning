import calculater 

if __name__ == "__main__":
    print(calculater.add(5, 3))
    print(calculater.subtract(5, 3))
    print(calculater.multiply(5, 3))
    print(calculater.divide(5, 3))

print(calculater.execute_operation('add', 10, 5))
print(calculater.execute_operation('subtract', 10, 5))