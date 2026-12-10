#Practice Problems

#Q1) Create a list of three fruits and print the first. 

fruits = ["Apple", "Banana", "Mango"]

print(fruits[0])

#Q2) Create a tuple of coordinates and show it can't be changed. 

coordinates = (10, 20)

print(coordinates)

#Q3) Create a set with a duplicate and show it's removed. 

numbers = (1, 2, 2, 3, 4)

print(numbers)

#Q4) Create a dict of name and age and look up by key. 

person = {"name":"Vishnu","age":21}

print(person["name"])
print(person["age"])

#Q5) Show that {} is a dict and set() is a set. 

a = {}
b = set()

print(type(a))
print(type(b))

#Q6) Print the type of a list, tuple, set, and dict. 

a = [1, 2, 3]
b = (1, 2, 3)
c = {1, 2, 3}
d = {"name": "Vishnu"}

print(type(a))
print(type(b))
print(type(c))
print(type(d))

#Q7) Use type() to compare a value's type to int. 

x = 10

print(type(x) == int)

#Q8) Use isinstance() to test an int against int and str.

x = 10

print(isinstance(x, int))
print(isinstance(x, str))

#Q9) Use isinstance() with a tuple of types (int, float). 

x = 10.5

print(isinstance(x, (int, float)))

#Q10) Explain why isinstance is preferred over type(). 

"""Ans: isinstance() is preferred because it also checks inherited types and allows checking
multiple types at once. It is more flexible when working with different types of objects."""

#Q11) Add a new key-value pair to an existing dict. 

person = {"name":"Vishnu","age": 21}
person["city"] = "Hyderabad"

print(person)

#Q12) Convert the string '42' to an int. 

x = "42"

result = int(x)

print(result)
print(type(result))

#Q13) Convert '3.14' to a float. 

x = "3.14"

result = float(x)

print(result)
print(type(result))

#Q14) Convert the number 100 to a string. 

x = 100
result = str(x)

print(result)
print(type(result))

#Q15) Convert 3.9 to an int and explain the result. 

x = 3.9
result = int(x)

print(result)

#Q16) Convert 7 to a float

x = 7
result = float(x)

print(result)
print(type(result))

#Q17) Predict bool(0), bool(''), bool('0'), bool(1). 

print(bool(0))
print(bool(""))
print(bool("0"))
print(bool(1))

#Q18) Convert 'abc' to a list of characters. 

x = "abc"
result = list(x)

print(result)

#Q19) Convert a list to a tuple and to a set. 

numbers = [1, 2, 2, 3, 4]
a = tuple(numbers)
b = set(numbers)

print(a)
print(b)

#Q20) Explain why int('3.5') fails and how to fix it. 

x = "3.5"
result = int(float(x))

print(result)

#Q21) Explain why int('abc') fails. 

"""The string "abc" is alphabet characters, not a valid integer.
So Python cannot convert it into an integer."""

#Q22) Show implicit conversion in 5 + 2.0. 

a = 5
b = 2.0
result = a + b

print(result)
print(type(result))

#Q23) Show True + 1 equals 2 and explain. 

result = True + 1

print(result)

#Q24) Explain why '5' + 3 fails. 

""" Ans: 5 is in quotes so it is a string and string and int cannot be added. Different data Types."""

#Q25) Fix '5' + 3 to produce the number 8. 

a = "5"
b = 3
result = int(a) + b

print(result)

#Q26) Fix '5' + 3 to produce the string '53'. 

a = "5"
b = 3
result = a + str(b)

print(result)

#Q27) Read a name with input() and greet the user. 

name = input("Enter your name: ")

print("Hello", name)

#Q28) Read an age with input(), add 1, and print. 

age = int(input("Enter your age: "))
age = age + 1

print("Next year age:", age)

#Q29) Read two numbers and print their sum (not concatenation). 

a = int(input("Enter Num1: "))
b = int(input("Enter Num2: "))

result = a + b

print("Sum:", result)

#Q30) Round 3.9 vs int(3.9) and explain the difference. 

x = 3.9

print(round(x))
print(int(x))

#Q31) Convert a set back to a sorted list. 

numbers = {5, 2, 8, 1, 3}
result = sorted(numbers)

print(result)

#Q32) Predict the type of 4 / 2 and int(4 / 2). 

a = 4 / 2
b = int(4 / 2)

print(a)
print(type(a))
print(b)
print(type(b))

#Q33) Build an age-in-months calculator reading input. 

age = int(input("Enter age: "))
months = age*12

print("Age in months:", months)

