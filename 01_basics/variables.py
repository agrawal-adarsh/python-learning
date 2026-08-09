x = 10
y = x

print("Before")
print(id(x))
print(id(y))

x = 20

print("After")
print(id(x))
print(id(y))

# List example mutable
numbers = [1, 2]

copy = numbers
copy.append(3)

print("Numbers:", numbers)
print("Copy:", copy)

# String example immutable
name1 = "Alice"
name2 = name1

name2 = "Bob"

print("Name1:", name1)
print("Name2:", name2)