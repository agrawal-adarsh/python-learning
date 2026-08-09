# Python Kya Hai?

- Java ka flow: Java Code (.java) -> javac -> Bytecode (.class) -> JVM -> Machine Code -> CPU

- Python ka flow: Python Code (.py) -> Python Interpreter -> Bytecode (.pyc) -> Python Virtual Machine (PVM) -> Machine Code

Dhyan dene wali baat:
Python bhi internally bytecode banata hai (.pyc files), lekin ye process automatically hota hai. Isliye log Python ko "interpreted language" bolte hain, jabki internally bytecode bhi generate hota hai.

# Java vs Python

| Java                    | Python                                                |
| ----------------------- | ----------------------------------------------------- |
| javac compile karta hai | Interpreter automatically compile + execute karta hai |
| `.class` file           | `.pyc` file                                           |
| JVM                     | Python Virtual Machine (PVM)                          |
| Statically Typed        | Dynamically Typed                                     |
| Verbose                 | Concise                                               |

# Java me Variable me kya store hota hai?

- Java me primitive me value store hoti hai. Lekin Objects me Reference
- Python me Python pehle object banata hai.Us object ko point karta hai.

# id()

- Python me ek mast function hota hai. Ye memory address nahi hota, balki object ka unique identity hota hai (CPython me aksar memory address jaisa dikhta hai, lekin is par depend nahi karte). 

# a = 10 b = 10 print(id(a)) print(id(b))

- Python immutable objects ko reuse karta hai. Ye optimization hai.

# Mutable vs Immutable

- Immutable -> int, float, bool, str, tuple
- Mutable -> list, dict, set

# Python me everything is an object.

- Java me : int x = 10; int primitive hai.
- Python me : x = 10 - 10 bhi object hai.

Ye bahut bada difference hai.

# Python ke Main Data Types

| Python | Java Equivalent | Mutable? | Real Use                |
| ------ | --------------- | -------- | ----------------------- |
| int    | int / Integer   | ❌ No     | IDs, Age, Count         |
| float  | double          | ❌ No     | Price, Salary           |
| bool   | boolean         | ❌ No     | Flags                   |
| str    | String          | ❌ No     | Name, Email             |
| list   | ArrayList       | ✅ Yes    | APIs, JSON Arrays       |
| tuple  | Immutable List  | ❌ No     | Coordinates, Fixed Data |
| set    | HashSet         | ✅ Yes    | Unique Values           |
| dict   | HashMap         | ✅ Yes    | JSON, Objects           |

Memory Trick: Immutable types change nahi hote, mutable types modify ho sakte hain.

# Python me sab object kyu hote hain?

- In Python, everything is treated as an object because every value is represented by an object internally. Even primitive-looking values like integers, strings, and booleans are objects with their own type, identity, and behavior. This provides a uniform object model, making the language simpler and more flexible. Every object has three important properties: identity (id), type (type), and value.

# list aur tuple me difference?

| List            | Tuple       |
| --------------- | ----------- |
| Mutable         | Immutable   |
| Square Bracket  | Parenthesis |
| More Memory     | Less Memory |
| Slightly Slower | Faster      |
| Dynamic Data    | Fixed Data  |

- List - User List, Products, Orders
- Tuple - Latitude Longitude (lat, lng), RGB (255,0,0), Database Composite Key

# set duplicate kaise remove karta hai?

- Set uses Hashing. Har object ka hash(object) nikalta hai. -> Hash same hua -> Equality check hoti hai -> Duplicate nahi add hota.
Example - {1,2,2,3} -> Internally - hash(2) -> Already present -> Duplicate reject.

# dict aur Java HashMap me similarity kya hai?

Both use key-value structure. Both use hashing internally for fast lookup. Average lookup O(1)

Difference 
java: HashMap -> Map<String,Integer> -> Generic.
Python: dict -> Dynamic typing.

# type() aur id() me difference?

- type() -> Returns object's class/type.
- id() -> Returns object's identity. (CPython me generally memory address jaisa dikhta hai.) Unique identity during object's lifetime.

# Mutable aur immutable ka production impact kya hai?

- Mutable object
Example - list Can be modified.
Good for - Shopping Cart, Employee List, Cache

- Immutable
Example - tuple, str, int, Benefits
Safer, Easy to share, Thread Safe, Less Bugs

# Python me variable kya hota hai?

- A variable in Python is a name that refers to an object. It does not store the actual value directly. Instead, it binds a name to an object in memory.
Example x = 10
x -> reference -> 10 (object)

# Mutable aur immutable me difference?
- Mutable : Can modify existing object. list, dict, set
- Immutable : Cannot modify existing object. int, float, str, tuple, bool

# id() kya return karta hai?

- Returns unique identity. Not guaranteed to be memory address. In CPython generally same.

# == aur is me difference?

- a = [1,2], b = [1,2], a == b (true), a is b (False) reason pointing to different object
- a = b, a is b (true) reason pointing to same object
== - Compares values.
is - Compares object identity.

# List copy karne ke kitne tareeke hain?
- a.copy(), list(a), a[:], copy.copy(a), copy.deepcopy(a)

# Shallow copy vs Deep copy?

- Shallow - Outer object copied, Nested object shared.
- Deep - Everything copied.
Example
a = [[1,2]]
b = copy.copy(a)
Memory
a ----┐
      ▼
   +--------+
   |  ---> [1,2]
   +--------+

b ----┘
Nested same.

Deep
a ---> [ ---> [1,2]]
b ---> [ ---> [1,2]]
Completely separate.

# Python me / aur // me difference?

- / performs true division and returns the quotient as a floating-point value. // performs floor division and returns the floor of the quotient. The result is not always an integer; it depends on the operand types.

# input() hamesha kis type ka data return karta hai?

- it always return string type

# == aur is me difference? (Revision)

- == - Compares values. internally __eq__() method ko call karta hai.
- is - Compares object identity.

# Python me and, or, not Java se kaise different hain?

- Aur Python me ye short-circuit evaluation bhi perform karte hain. Ye term yaad rakh. Short Circuit Evaluation

# Production code me string concatenation ke bajay f-string kyu prefer karte hain?

- f-string is preferred because it is more readable, more concise, and generally faster than string concatenation or str.format(). It also reduces errors when mixing variables and strings.

# Difference between if and match

- if is used for evaluating arbitrary boolean conditions, ranges, and complex expressions. match is mainly used for pattern matching and selecting behavior based on the structure or value of an object. When there are many fixed cases, match is usually cleaner and more readable than a long if-elif chain.

# Python me indentation mandatory kyu hai?

- Python uses indentation to define code blocks instead of braces ({}). This makes the code structure explicit, improves readability, and enforces a consistent coding style across projects. 

# x = 5
if x:
    print("Hello")

- Hello

# x = 0
if x:
    print("Hello")
else:
    print("Bye")

- Bye

# Truthy aur Falsy kya hote hain?

- Python me har object ko boolean context me evaluate kiya ja sakta hai.

Falsy values: False, None, 0, 0.0, '', [], {}, set()

Baaki almost sab Truthy hote hain.
Example if []: False, if [1]: True, if "": False, if "Java": True

# range() actually kya hai?

- numbers = range(5), print(numbers) -> range(0, 5) (Ye list nahi hai, Ye Range Object hai.)

# Python list kyu nahi return karta?

- range(1000000000) if List return karta. Kitni memory lagti? Bahut.
- Isliye Python smart hai. Ye saare numbers memory me store nahi karta. Ye lazy sequence banata hai. Jab zarurat hoti hai tab next number generate karta hai. Isi concept ko bolte hain Lazy Evaluation.

# form of ranges

- range(5)       - 0 1 2 3 4
- range(2,8)     - 2 3 4 5 6 7
- range(2,20,3)  - 2 5 8 11 14 17 (2 - 20 with diff of 3)
- range(10,0,-1) - 10 9 8 7 6 5 4 3 2 1 (reverse -1)

note: first element incuded and last is exculded.

# range() vs list(range())

| range                | list(range())           |
| -------------------- | ----------------------- |
| Lazy                 | Eager                   |
| Less Memory          | More Memory             |
| Faster for iteration | More memory consumption |


# Why is range memory efficient?

- range() does not store all values in memory. It generates numbers lazily when they are requested.

# break vs continue

- break the loop and skip all iteration when break excecuted whereas contine skip only one iteration.

# enumerate() vs range(len(list))

- for i,item in enumerate(list):
Advantages - Cleaner, Readable, No indexing mistakes, Pythonic

# What does zip() do?

- iterate over two list together
for n,s in zip(names,salary):

# Why named arguments?

create_user(name,age,salary,city,email,phone) - 6 parameter. Confusing

create_user(name="Adarsh",salary=50000,phone="9876543210") Much readable.

# Why Python doesn't require return type?

- Python is dynamically typed. The return value's type is determined at runtime, so the programmer does not need to declare it explicitly.

# Can Python return multiple values?

- def calculate(a,b):
    return a+b,a-b 
yes Python internally Tuple return(return (15,5)) karta hai.

# Difference between return and print()

- return give output of a function which can be cunsume by any variable or display using print and also return function execution ko bhi terminate kar deta hai. whereas print is used to display things in console.



