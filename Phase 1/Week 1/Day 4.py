#Class Practice Problems

#complex
z=2+3j
print(z.real)     #2.0
print(z.imag)      #3.0
print(type(z))    #<class "complex">

#reading vs changing a global inside a function
"""count=0

def increment_wrong():
    count=count+1    #error

def increment_right():
    global count     #declare
    count=count+1

increment_right()
print(count)
"""


#None
result=None
print(result)                #None
print(type(result))          #<class "NoneType"
print(result is None)        #True

def do_nothing():
    pass
print(do_nothing())


#Practice Problems 

#Q1) Define global vs local scope in your own words.

"""Ans: Global variable: A variable created outside a function.
It can be accessed throughout the program.
Local variable: A variable created inside a function.
It can normally be accessed only inside that function."""

#Q2) Show a function reading a global variable.

name = "Vishnu"

def greet():
    print(name)

greet()

#Q3) Explain why increment without global fails.

#Example Code:
"""count = 10

def increment():
    count += 1

increment()
"""
"""Ans: Python treats count as a local variable because we are assigning a value to it inside the function.
 But we try to read it before assigning it."""

#Q4) Fix a counter function using the global keyword.

count = 0

def increment():
    global count
    count += 1

increment()
increment()

print(count)

#Q5) Explain 'local variable referenced before assignment'.
"""
def example():
    print(x)
    x = 10

example()
"""
#It happens when Python tries to access a local variable before it has received a value.

#Q6) State the LEGB lookup order.

"""Ans:
LEGB is the order Python follows when searching for a variable.
1. L - Local: Inside the current function.
2. E - Enclosing: Inside the outer function.
3. G - Global: At the module level.
4. B - Built-in: Python's built-in names."""

#Q7) Show a local variable is invisible outside its function.
"""
def my_function():
    x = 100
    print(x)

my_function()

print(x)
"""
#Q8) Explain why parameters/returns beat globals.

"""Ans: Using parameters and return values is better than using global variables 
because it makes functions self-contained,easier to understand, test, and maintain. 
Global variables can be changed bydifferent functions, making programs harder to manage. """

#Q9) Create an int, a float, and a complex number; print each type.

a = 10
b = 10.5
c = 2 + 3j

print(type(a))
print(type(b))
print(type(c))

#Q10) Show that Python ints have no overflow (2**100).

number = 2 ** 100

print(number)
print(type(number))

#Q11) Use underscores as digit separators in a large int.


number = 1_000_000
print(number)

#Q12) Predict 7/2, 7//2, 7%2, 7**2.

print(7 / 2)
print(7 // 2)
print(7 % 2)
print(7 ** 2)

#Q13) Explain why 0.1 + 0.2 != 0.3.

print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)

#Q14) Check if a number is even using %

n = 98

if n % 2 == 0:
    print("Even")
else:
    print("Odd")

#Q15) Get the real and imaginary parts of 2+3j.

z = 2 + 3j

print(z.real)
print(z.imag)

#Q16) Write a string with an apostrophe two different ways.

text = "I'm learning Python"
print(text)

text = 'I\'m learning Python'
print(text)

#Q17) Write a 3-line string using triple quotes.


text = """Hello,
I am Vishnu.
I Love to watch F1."""

print(text)

#Q18) Index the first and last character of a string.

s = "Redemption"

print(s[0])
print(s[-1])

#Q19) Slice the first three characters of 'Python'.

s = "Python"

print(s[0:3])

#Q20) Get the length of a string.

s = "NightFury"

print(len(s))

#Q21) Concatenate and repeat strings.

a = "Hello"
b = "Spartan"

print(a +" "+ b)
print(a*3)

#Q22) Uppercase, lowercase, and strip a string.

s = "  Bonjour Vishnu!  "

print(s.upper())
print(s.lower())
print(s.strip())

#Q23) Split 'a,b,c' on commas.

s = "a,b,c"
result = s.split(",")

print(result)

#Q24) Explain why strings are immutable.

#Ans: Strings are immutable as their original characters cannot be changed after creation.

#Q25) Produce booleans from four comparisons.

a = 10
b = 5

print(a > b)
print(a == b)
print(a != b)
print(b <= a)

#Q26) List all the falsy values in Python.

print(bool(0))
print(bool(0j))
print(bool(None))
print(bool(""))
print(bool([]))

#Q27) Predict bool(0), bool('hi'), bool([]), bool(None).

print(bool(0))  
print(bool("hi"))
print(bool([]))
print(bool(None))

#Q28) Count Trues in a list using sum().

items = [True, False, True, True, False]

true_count = sum(items)
print(true_count)

#Q29) Create a None variable and test it with is None. 

x = None

if x is None:
    print("Value is None")
else:
    print("Value is not None")

#Q30) Show a function with no return gives None. 

def greet():
    print("Hello Vishnu")

result = greet()

print(result)

#Q31) Explain why 'is None' is preferred over '== None'. 

#Ans: Because None is a singleton object in Python, is None is the correct and recommended identity check. 

#Q32) Compute the average of three test scores and print with 2 decimals. 

score1 = 85
score2 = 90
score3 = 95

average = (score1 + score2 + score3) / 3

print(f"Average: {average:.2f}")


