list = [x*x for x in range(11)]

print(list)

numbers=[1,2,3,4,5,6,7,8,9,10]

numbers = [x for x in numbers if x%2==0]

print(numbers)

listString = ["java","python","react"]

newString = [x.upper() for x in listString]
print(newString)

list1 = [[1,2],[3,4],[5,6]]

compressedList = [x for l in list1 for x in l]
print(compressedList)

numbers = [88,88]

largest = float("-inf")
second = float("-inf")

for i in range(len(numbers)):
    if numbers[i] > largest:
        second = largest
        largest = numbers[i]
    elif numbers[i] > second and numbers[i] != largest:
        second = numbers[i]

print("Maximum:", largest)
print("Second Maximum:", second)

d = {}


