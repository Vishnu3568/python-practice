#Q1) Write a program to display your name, age, city and profession using a single print() statement. Each value must appear on a separate line.

print("VIshnu\n21\nHyderabad\nFinal yr B.Tech Student")

#Q2) Create three variables a, A and a1. Assign different values and print their sum.

a = 15
A = 52
a1 = 25

print(a + A + a1)

#Q3) Write a program that prints three programming languages separated by \| using the sep parameter.

print("Python","Java","C",sep="/|")

#Q4) Print Starting Python and Let's Code on the same line using two print() statements and the end parameter.

print("Starting Python",end=" ")
print("Let's code")

#Q5) Write a program that prints a Windows file path C:\Python\Projects\Practice correctly.

print("C:\\Python\\Projects\\Practice")

#Q6) Write an if-else program that checks whether a student has passed. If marks are 40 or above, print Pass; otherwise, print Fail.

marks = int(input("Enter your marks: "))

if marks >= 40:
    print("Pass")
else:
    print("Fail")

#Q7) Find and correct the indentation error:

# Error: Both print statements must be on new lines and indented inside the if block.
"""if 10 > 5:
    print("10 is greater")
    print("This is Python")
"""
    
#Q8) Predict the output of this code:

name = "Vishnu"
Name = "Mihir"
NAME = "Ram"
print(name)
print(Name)
print(NAME)


name, age = "Vishnu", 21
print(name,age,sep=",",end="\n")

print("06","12","2036",sep="-",end="\n")

x=y=z=3
print(x,y,x,sep="*",end="\n")

fruits = ["apple", "banana", "cherry"]
first, second, third = fruits

print(fruits)
