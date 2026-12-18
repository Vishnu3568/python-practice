#Week 1 Day 1

#Q1) Write a python program to print Hello, World!

print("Hello, Worlds!")

# Print your name, age, college name and city on four separate lines.

print("Name: U. Vishnu Vardhan")
print("Age: 21 yrs")
print("College name: MLR INSTITUTE OF TECHNOLOGY")
print("City: Hyderabad")

#Q3) Write a program to print the following pattern usng separate print statements: Python, Java, C, Javascript.

print("Python")
print("Java")
print("C")
print("Javascript")

#Q4) Print your name and city in a single line. 

print("Name: Vishnu Vardhan, City: Hyderabad")

#Q5) Perform addition, Subtraction and Multiplication.

print(65 + 55)
print(89 - 32)
print(50 * 5)

#Q6) Wi=rite a program to print the following output exactly as shown.

'''Expected output: 
Welcome to Python Programming.
I am learning Python.
I will practice everyday.'''

print("Welcome to Python Programming.")
print("I am learning Python.")
print("I will practice everyday.")

#Q7) Write three print statements on a single line usinf semicolons.

print("Name: U. Vishnu Vardhan ,Age: 21 yrs ,City: Hyderabad")

#Q8) Perform addition, subtraction and multiplication using three statements on one line.

print(65 + 98); print(25 - 10); print(15 * 5)

#Q9) write an if statement if age is greater than or equal to 18.

age = 21
if age >= 18:
    print("Age is greater than 18.")

#Q10) Write an if statement with two indented print statements.

age = 45

if age >=18:
    print("Age is greater than 18.")
    print("You are eligible to vote.")

#Q11) Create a variable name age and Age.

age = 21
Age = 18

print(Age)
print(age)

#Q12) Demonstrate the difference between name, Name and NAME.

name = "Vishnu"
Name = "Sindhu"
NAME = "Mihir"

print(name)
print(Name)
print(NAME)

#Q13) Write a program with three single-line comments

# Displaying name
print("Vishnu")

# Displaying age
print(21)

# Displaying city
print("Hyderabad")

#Q14) Demonstrate proper spaces around arithmetic and assignment operators. 

a = 10
b = 20

addition = a + b
subtraction = a - b
multiplication = a * b

print(addition)
print(subtraction)
print(multiplication)

#Q15) Demonstrate proper spaces around arithmetic and assignment operators. 

a=10
b=20
result=a+b

print(result)

a = 10
b = 20
result = a + b

print(result)

#Q16) Combine comments, multiple statements, indentation and case-sensitive variables.

#Student details

name  = "Vishnu"
Name = "Rahul"
age = 21

#Display student information

print(name)
print(Name)

#Checking age
age = 22
if age >= 18:
    print("Eligible to vote")
    print("Adult Student")

print("Program Completed")


# Week 1 Day 2

#Q1) Print your name, age, and city on three separate lines.

name = "Vishnu"
age = 21
city = "Hyderabad"

print(name)
print(age)
print(city)

#or
print("Vishnu\n21\nHyderabad")

#Q2) Print three values separated by hyphen using sep.

print("Hyderabad","Delhi","Manali", sep = "-")

#Q3) Print Loading... then done on the same line using end.

print("Loading...",end=" ")
print("Done")

#Q4) Print a date as 2024/04/15 usinf sep.

print("2024","04","15",sep = "/")

#Q5) Use \n to print a two-line address from one print cell.

print("ASR YSR TOWERS, MIYAPUR\n Hyderabad, Telangana")

#Q6) Use \t to print a name and score in aligned columns.

print("Name: \tScore")
print("Vishnu: \t95")

#Q7) Print a Window file path with literal backslashes.

print("C:\\Users\\uvish\\OneDrive\\Desktop\\Consisteny.AI\\Python Practice")

#Q8) Print a sentence containning double quotes.

print("Mihir said,\"Let's go to Kashmir next month.\"")
print("Vishnu said,\"Let's go to Manali next month.\"")

#Q9) Build a sentence from name and age using an f-string.

name = "Vishnu"
age = 21

print(f"I am {name}, and i am {age}yrs old.")

#Q10) Build the above sentence using comma separated print.

name = "Vishnu"
age = 21

print("My name is", name,",I am", age,"yrs old.")

#Q11) Build the same sentence using + and str()

name = "Vishnu"
age = 21

print("My name is ")

#Q12) Explain why 'Age:' + 25 fails and fix it three ways.

print("Age: ",str(25))
print("Age:", 25)
print("Age:", {25})

#Q13) Print pi rounded to 2 decimal places with an  f-string.

pi = 3.151592653589793
print(f"Pi: {pi:.2f}")

#Q14) print 1250000 with thousand separators. 

num = 1250000
print(f"{num:,}")

#Q15) print 0.256 as a percentage with one decimal. 

num = 0.256
print(f"{num:.1%}")

#Q16) Print an empty line between two messages.

print("My name is Vishnu.")
print()
print("I am learning Python.")

#Q17) Predict output: print('a','b', sep ='!') then print ('c').

print('a','b', sep='!')
print('c') 

#Q18) Print a 3x3 box of stars using \n in one string. 

print("***\n***\n***")

#Q19) Add an inline comment explaining a line of code.

age = 21  # this stores the age of a person
print(age) # this prints the age i.e 21 stored in variable age

#Q20) Write a 3-line block comment using #

# I am Vishnu.
# I am Learning Python Programming.
# I will practice python programming daily.

#Q21) Write a multi-line comments using triple quotes.

"""This is a python comment
and i am writing a triple line comment
in python programming language.
"""

#Q22) Comment out a line of code so that it doesn't run.

print("Hello World!")
#print("This line will not be executed.")
print("Thank you!")

#Q23) Write a function with a one-line docstring.

def hi():
    "Showing a welcome message."
    print("Welcome to python practice.")

hi()

# Q24) Print a function's docstring via __doc__.

def hi():
    """Display a welcome message.""" 
    print("Hello Vishnu!")

print(hi.__doc__)

#Q25) sep and end problem

print("1","2","3", sep="-", end="!\n")
print("next")

#Q26) Print ‘ Total: $1,250.50 (20.0% off)’ from total = 1250.5

total = 1250.5
discount = 0.2

print(f"Total: ${total:,.2f} ({discount:.1%}off)")

# Week 1 Day 3

