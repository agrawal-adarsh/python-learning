str  = "Adarsh"
vowels = "aeiou"
count = 0

for i in str:
    if i.lower() in vowels:
        count += 1
print(count)