numbers=[10,25,4,88,16]

max = numbers[0]

for i in range(1, len(numbers)):
    if numbers[i] > max:
        max = numbers[i]
print(max)