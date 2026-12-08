# Practice Problems

#Q1) Start at 0 and use += to reach 10 in two steps.

x = 0
x+=6
x+=4

print(x)

#Q2) Use -= to subtract from a score.

score = 10
score -= 5

print(score)

#Q3) Double a value with *=

x = 2
x*=2
print(x)

#Q4) Build a string 'Python' using += from 'Py'

name = "Py"
name += "thon"

print(name)

#Q5) Predict: x=10; x//=3; print(x)

x = 10
x//= 3

print(x)

#Ans: x is 3

#Q6) Predict: x=10; x%=4; print(x)

x = 10
x%= 4

print(x)

#Ans: x is 2

#Q7) Predict: x=2; x**=4; print(x)

x = 2
x**= 4

print(x)

#Ans: x is 16

#Q8) Rewrite count = count + 1 using +=

count = 0
count += 1

print(count)

#Q9) Accumulate a running total of [10,20,30] by hand with +=

total = 10
total +=20
total +=30

print(total)

#Q10) Explain why x += 5 needs x to already exist

"""Ans: x += 5 needs x to already exist as python needs to know the original values of 
 x before it adds 5 to x"""

#Q11) Create variables for your name, age, height, and student status.

name ="Vishnu"
age = 21
height = 5.8
is_student = True

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))

#Q12) Predict output: x=5; y=x; x=10; print(x,y)

x = 5
y = x
x = 10
print(x,y)

#Ans: 10 5

#Q13) Show a variable changing type from int to str to list

x = 95
print(type(x))

x = "Vishnu"
print(type(x))

x = [2, 4, 6]
print(type(x))

#Q14) List the five hard rules for naming a variable

"""Ans:
1) A variable name must start with a letter or underscore (_).
2) It cannot start with a digit.
3) It can contain letters, digits and underscores.
4) Spaces and special characters such as @, #, - are not allowed.
5) Python keywords such as if, for and class cannot be used as variable names."""

#Q15) Classify 8 names as valid or invalid and explain each

"""Ans: 
student_name - valid
age2         - valid
_marks       - valid
totalMarks   - valid
2ndStudent   - invalid
first-name   - invalid
class        - invalid
user name    - invalid"""

#Q16) Why does 2score = 1 fail but score2 = 1 work?

"""Ans: 2score = 1 fails as it starts with a digit."""

#Q17) Why does class = 5 fail?

"""Ans: Class is a recserved keyword hence it fails."""

#Q18) Rewrite badly-named variables into descriptive snake_case.

n = "Vishnu"
a = 21
x = 5000
s = "MLR Institute of Technology"

#Descriptive variable names in snake_case:

Student_name = "Vishnu"
Student_age = 21
Student_fees = 5000
Student_college = "MLR Institute of Technology"

#Q19) Name a constant for the maximum login attempts

MAX_ATTEMPTS = 5

#Q20) List four Python keywords you cannot use as names

"""Ans:Class, if, for, while, def,return,import, with"""

#Q21) Show that age, Age, and AGE are three different variables.

age = 25
Age = 30
AGE = 35

print("Value of age:", age)
print("Value of Age:", Age)
print("Value of AGE:", AGE)

#Q22) Give the four naming conventions and what each is for.

"""Ans: snake_case - Variables and functions
        UPPER_CASE - Constants
        PascalCase - Classes
        _leading_underscore - internaal / non-public names"""

#Q23) Create a valid variable name using an underscore prefix

_username = "Vishhhnn_95"
print(_username)

#Q24) Assign 1, 2, 3 to x, y, z in one line

x,y,z = 1,2,3

print(x,y,z)

#Q25) Assign the value 0 to three variables in one line

a = b = c = 0

#Q26) Swap two variables without a temp variable

x = 69
y = 96
x,y = y,x

print(x)
print(y)

#Q27) Unpack a 2-element list into two variables

numbers = [10,20]
a,b = numbers

print(a)
print(b)

#Q28) Unpack a 3-item list of fruits into three names.

fruits = ["Apple", "Banana", "Mango"]

fruit1, fruit2, fruit3 = fruits

print(fruit1)
print(fruit2)
print(fruit3)

#Q29) Predict the error: a, b = 1, 2, 3

"""Ans There are three values but only two variables are declared."""


#Q30) Assign name and age together from two values.

name, age = "Vishnu", 21

print(name,age)

#Q31) Print a single variable

x = 150

print(x)

#Q32) Print three variables comma-separated.

a,b,c = 5,10,15

print(a,b,c,sep=",")

#Q33) Print a sentence mixing text and two variables via f-string.

name = "Vishnu"
age = 21

print(f"My name is {name} and I am {age} years old.")

#Q34) Join first and last name variables with +.

first ="Vishnu"
last ="Vardhan"

full_name = first +" "+ last

print(full_name)

#Q35) Print 'Age: 25' by concatenating with str().

age = 25

print("Age: " + str(age))

#Q36) Explain why 'Score: ' + 90 fails

"""Ans:'Score:' + 90 fails as we cannot concatenate a string and an integer."""

#Q37) Build a full profile line from four variables using an f-string.

name = "Vishnu"
age = 21
city = "Hyderabad"
course = "B.Tech Final Year"

print(f"My name is {name}, I am {age} years old, I live in {city}, and I study {course}.")

#Q38) Compute area = length * width and print it in a sentence.

length = 10
width = 5

area = length * width

print(f"The area of the rectangle is {area}.")

#Q39) Swap three variables in a cycle (a->b->c->a)

a = 10
b = 20
c = 30

a, b, c = c, a, b

print(a, b, c)

#Q40) Assign multiple values then swap two of them.

a, b, c = 10, 20, 30

a, b = b, a

print(a,b,c)

#Q41) Predict output of a chained assignment then reassignment.





