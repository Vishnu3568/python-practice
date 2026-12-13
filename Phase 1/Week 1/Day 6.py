#Practice Problems

#Q1) Print your name, course, and year on three lines using one print with \n.

print("Vishnu\nB.Tech\n4th Year")

#Q2) Print '1 | 2 | 3' using sep.

print(1, 2, 3, sep=" | ")

#Q3) Build 'Asha is 25' three ways: f-string, comma, and +.

name = "Asha"
age = 25

print(f"{name} is {age}")
print(name, "is", age)
print(name + " is " + str(age))

#Q4) Swap two variables and print before/after.

x = 10
y = 20

print("Before:", x, y)
x, y = y, x
print("After:", x, y)

#Q5) Assign 0 to three counters in one line.

a = b = c = 0
print(a, b, c)

#Q6) Classify 6 identifiers as valid/invalid with reasons.

"""Ans:
1. user_name -> Valid (letters and underscores are allowed)
2. _age      -> Valid (identifiers can start with an underscore)
3. score2    -> Valid (digits are allowed after the first character)
4. 2score    -> Invalid (identifiers cannot start with a digit)
5. my-var    -> Invalid (hyphens are not allowed; treated as subtraction)
6. for       -> Invalid (reserved Python keyword)
"""

#Q7) Convert '2024' to int, add 1, print as a string message.

year = "2024"
next_year = int(year) + 1
print(f"Next year is {next_year}")

#Q8) Compute 17 // 5 and 17 % 5 and explain what each means.

print("17 // 5 =", 17 // 5)
print("17 % 5 =", 17 % 5)

"""Ans: 17 // 5 gives 3, which is the floor division quotient (whole times 5 fits into 17).
17 % 5 gives 2, which is the remainder left over after dividing 17 by 5."""

#Q9) Check if 48 is even and if 'a' is in 'apple'.

print(48 % 2 == 0)
print("a" in "apple")

#Q10) Print pi to 3 decimal places.

pi = 3.14159265
print(f"{pi:.3f}")

#Q11) Read a number with input(), double it, and print.

num = int(input("Enter a number: "))
print(num * 2)

#Q12) Explain and fix: 'Total: ' + 500.

"""Ans: 'Total: ' + 500 raises a TypeError because a string and an integer cannot be concatenated directly.
Fix: convert 500 with str() or use an f-string."""

print("Total: " + str(500))
print(f"Total: {500}")

#Q13) Uppercase a name, then show the original is unchanged.

name = "Vishnu"
upper_name = name.upper()

print(upper_name)
print(name)

#Q14) Count how many of [True, False, True, True] are True.

flags = [True, False, True, True]
print(sum(flags))

#Q15) Write a counter function using the global keyword.

count = 0

def increment():
    global count
    count += 1

increment()
increment()
print(count)

#Q16) Slice 'Programming' to get 'gram'.

word = "Programming"
print(word[3:7])

#Q17) Convert the list [1,1,2,3,3] to a set, then to a sorted list.

nums = [1, 1, 2, 3, 3]
unique_nums = set(nums)
sorted_nums = sorted(unique_nums)

print(unique_nums)
print(sorted_nums)

#Q18) Predict the type of 10 / 2, then convert to int.

result = 10 / 2
print(type(result))   # Prediction: <class 'float'>

result_int = int(result)
print(result_int, type(result_int))

#Q19) Print a receipt line: item, qty, price with aligned tabs.

print("Item\tQty\tPrice")
print("Pen\t2\t20")

#Q20) Explain why 0.1 + 0.2 prints 0.30000000000000004.

print(0.1 + 0.2)

"""Ans: Floating-point numbers are stored in binary (IEEE 754).
0.1 and 0.2 cannot be represented exactly in binary, so adding their approximations yields 0.30000000000000004."""

#Q21) Write a docstring for a function and print it via __doc__.

def greet():
    """Prints a greeting message."""
    print("Hello!")

print(greet.__doc__)

#Q22) Build a dict of 3 capitals and look one up.

capitals = {"India": "New Delhi", "Japan": "Tokyo", "France": "Paris"}
print(capitals["India"])

#Q23) Read two numbers and print their sum and product.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum:", a + b)
print("Product:", a * b)

#Q24) Round 2.675 to 2 decimals and explain any surprise.

print(round(2.675, 2))

"""Ans: It prints 2.67 instead of 2.68 because 2.675 cannot be stored exactly in binary floating-point
(its actual stored value is slightly less than 2.675), so round() rounds it down to 2.67."""

#Q25) Show True + True + False equals 2.

print(True + True + False)

#Q26) Validate: is 'for' a legal variable name? Why not?

"""Ans: No, 'for' is not a legal variable name because it is a reserved Python keyword used for loops."""

#Q27) Convert 3.99 to int and round(3.99); compare.

x = 3.99
print("int(3.99):", int(x))
print("round(3.99):", round(x))

"""Ans: int(3.99) truncates the decimal part and gives 3, whereas round(3.99) rounds to the nearest integer and gives 4."""

#Q28) Make a multi-line string address and print it.

address = """ASR YSR Towers, Miyapur
Hyderabad, Telangana
India"""
print(address)

#Q29) Compute a 15% tip on a bill read from input.

bill = float(input("Enter bill amount: "))
tip = bill * 0.15
print(f"Tip (15%): {tip:.2f}")

#Q30) Write a mini profile: name, age, city, student(bool) via f-string.

name = "Vishnu"
age = 21
city = "Hyderabad"
is_student = True

print(f"Name: {name}, Age: {age}, City: {city}, Student: {is_student}")

