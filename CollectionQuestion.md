# Python me new keyword kyu nahi hai?

- Python automatically creates objects by calling the class constructor. The new keyword is unnecessary because object creation is handled internally by the language runtime.

# Difference between append() and extend()

- extend is to increase the size list with same no. of element given in anuther list whereas append just only add one element in the list

- a = [1,2], b = [3,4] a.append(b) -> [1,2,[3,4]]
- a.extend(b) -> [1,2,3,4] Ye list ke har element ko individually add karta hai.

# Why is append() Average is O(1)

- numbers.append(10) Har baar shifting Nahi hoti hai. Python internally extra capacity allocate karta hai.
Kabhi resize hua -> O(n)
Overall -> Amortized O(1)

# pop() vs remove()

- pop is index base, remove is value base 

# sort() vs sorted()

- sort modify orginal list
- sorted give new list original list safe rehti hai. Production me zyada use hota hai.

# What is List Comprehension? When should we use it?

- List comprehension is a concise and Pythonic way to create a new list by transforming or filtering elements from an iterable in a single expression. ✔ Transformation, ✔ Filtering, ✔ Cleaner code

# Suppose tere paas 10 million users ki list hai. Tujhe sirf unke names uppercase me convert karne hain. Tu choose karega:
1. Traditional loop
2. List comprehension
Aur kyu?

- List comprehension - Short, Readable, Fast, Pythonic
- Since we are only transforming every element into uppercase, list comprehension makes the code concise and easier to maintain.

# dic me list ko key kyo ni rakh sakte?
A dictionary uses a hash table internally. Every key must have a hash value. If a key changes after insertion, its hash value may also change, and the dictionary will no longer be able to locate the value correctly. Therefore, dictionary keys must be immutable (or more precisely, hashable).

# Why don't we need a class for every utility function in Python?

- Python supports procedural, object-oriented, and functional programming paradigms. Functions are first-class objects, so they can exist independently without being inside a class. Therefore, if a function does not require object state (self) or class state (cls), there is no need to wrap it inside a class.
- Python supports static methods, but unlike Java, functions can exist independently at module level. Therefore, for a simple stateless utility function, we don't need to create a class just to hold a static method.

# Python me module kya hota hai?

- A module is a Python file (.py) that contains Python code such as functions, classes, variables, and statements, which can be imported and reused in another Python file.

# import module aur from module import function me difference?

- import calculater -> calculater.add(5, 3) Module namespace ke through function access karte ho.
- from calculater import add  add(5, 3)  Direct function access.

import module imports the module and we access its members using the module name, while from module import function imports a specific member so it can be used directly without the module prefix.

# __name__ kya hota hai?

- __name__ ek special built-in module variable hai jo current module ka name represent karta hai.

# if __name__ == "__main__" ka purpose kya hai?

- It is used to ensure that a block of code runs only when the Python file is executed directly, and not when the file is imported as a module.

# Python me functions ko first-class objects kyu kaha jata hai?

- Functions are called first-class objects because they can be assigned to variables, passed as arguments, returned from other functions, and stored in data structures just like other objects.

# Function ko argument ke roop me kaise pass kar sakte hain?

- assume add is a function we just need to write opration = add we write add without () small bracket

# Lambda function kya hai?

- A lambda is a small anonymous function written as a single expression, generally used for short-lived operations.

# add aur add() me difference kya hai?

- add is used to when we want asign that function to variable
- add() is used when we need to call that function

# Lambda function kya hota hai aur kab use karna chahiye?

- A lambda is a small anonymous function written as a single expression, generally used for short-lived operations.

# map() kya return karta hai Python 3 me?

- map() returns a map iterator object that lazily applies the function to elements of an iterable.

# map() aur list comprehension me difference?

| `map()`                   | List Comprehension                      |
| ------------------------- | --------------------------------------- |
| Lazy                      | Eager                                   |
| map object                | List                                    |
| Function transformation   | Transformation + filtering possible     |
| Large pipelines me useful | Simple transformations me very readable |


# filter() kya karta hai?

- filter() returns an iterator containing elements for which the given predicate function evaluates to True.

# reduce() ka use kab karte hain?

- reduce() is used when we want to progressively combine all elements of an iterable into a single result.

# map() lazy kyu hai?

- 

# Ye kya print karega?

numbers = [1, 2, 3]
result = map(lambda x: x * 2, numbers)
print(list(result)) [2,4,6]
print(list(result)) []

- in java as soon as we use terminal operation in stream then it closed doing another operation on that will not work. illegalstateexception
- Python me bhi iterator consumption ka similar behavior hai. yaha error ni ayegi

# Java Stream aur Python map/filter/reduce me conceptual similarity kya hai?

- 
