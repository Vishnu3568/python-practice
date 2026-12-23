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

'''Q1) Create variables for a student's name, college name, and semester fee, then calculate the 
total fee for two semesters using *=. Print the student's details and total fee using an f-string.'''

Student_name = "Vishnu"
College_name = "MLR INSTITUTE OF TECHNOLOGY"
semester_fee = 50000

semester_fee *= 2

print(f"Student Name: {Student_name}")
print(f"College Name: {College_name}")
print(f"Semester Fee: {semester_fee}")

'''Q2) A customer adds three products costing ₹500, ₹750, and ₹250 to a shopping cart;
 use += to maintain the running total and print the final bill.'''

item_1 = 500
item_1 += 750
item_1 += 250

total = item_1
  
print(f"Final Bill: {total}")

'''Q3)Store an employee's monthly salary in a variable, subtract ₹2,000 as a deduction using -=,
 and print the employee's final salary. '''

salary = 79000
salary -= 2000
print(f"Final Salary: {salary}")

'''Q4) Create variables to store a user's name, age, email, and account status,
 then print each variable along with its data type using type().'''

user_name = input("Enter username: ")
age = int(input("Enter age: "))
email = input("Enter Email:")
account_status = input("Account Status:")

print(user_name, type(user_name))
print(age, type(age))
print(email, type(email))
print(account_status, type(account_status))

'''Q5)A shop has 100 products in stock, sells 15 products, and receives 30 new products;
 update the stock using augmented assignment operators and print the remaining inventory.'''

total_products = 100
total_products -= 15
total_products += 30

print(f"Remaining Inventory: {total_products}")

'''Q6)Create two bank account variables with balances of ₹5,000 and ₹8,000,
 then swap their balances without using a third variable and display both balances.'''

acc_1 = 5000
acc_2 = 8000

acc_1,acc_2 = acc_2,acc_1

print(f"Balance of account 1: {acc_1}")
print(f"Balance of account 2: {acc_2}")

'''Q7) Create a constant named MAX_LOGIN_ATTEMPTS with a value of 5, maintain a user's failed login 
attempts using +=, and print how many attempts remain.'''

MAX_LOGIN_ATTEMPTS = 5

failed_attempts = 0

failed_attempts += 1
failed_attempts += 1

remaining_attempts = MAX_LOGIN_ATTEMPTS - failed_attempts

print(f"Maximum attempts: {MAX_LOGIN_ATTEMPTS}")
print(f"Failed attempts: {failed_attempts}")
print(f"Remaining attemppts: {remaining_attempts}")

'''Q8) Store an employee's name, age, salary, and department in four variables,
then assign all four values to another set of variables using multiple assignment and print the employee profile.'''

name = "Vishnu"
age = 21
Salary = 896500
department = "I.T. Department"

emp_name, emp_age, amp_salary, emp_department = name, age, Salary, department

print(f"Employee Name: {emp_name}")
print(f"Employee Age: {age}yrs")

'''Q9) Store a product price of ₹2,000, apply a discount of ₹500 using -=,
 and calculate the final price with an f-string that displays the product name and discounted price.'''

product_name = "C.M.F. Ear Buds"
product_price = 2000
product_price -= 500

print(f"I have brought {product_name} at a discounted price of {product_price}")

'''Q10) Create variables for three students' names and assign them to three variables in one line,
 then swap the first and third students and print the updated enrollment order.'''

stud_1 = "Vishnu"
stud_2 = "Ram"
stud_3 = "Mihir"

student_1, student_2, student_3 = stud_3,stud_2,stud_1

print(f"Student 1: {student_1}")
print(f"Student 2: {student_2}")
print(f"Student 3: {student_3}")


# Week 1 Day 4

'''Q1) Create a function that accepts an employee's basic salary and bonus as parameters,
 calculates the total salary, and returns the result. Print the employee's total salary using an f-string.'''

emp_salary = int(input("Enter Salary: "))
emp_bonus = int(input("Enter Bonus: "))

total_salary = emp_salary + emp_bonus

print(f"Employee's Total Salary: {total_salary}")

'''Q2) Create a global variable cart_total = 0 and write a function that accepts a product price
 and returns the updated cart total without modifying the global variable.'''

cart_total = 0

def add_to_cart(price):
    return cart_total + price

cart_total = add_to_cart(500)
cart_total = add_to_cart(750)
cart_total = add_to_cart(250)

print(f"Total cartvalue: {cart_total}")

'''Q3) Store marks of three subjects in separate variables, calculate their average, and
 display the result rounded to two decimal places. Use a function to perform the calculation.
'''

sub_1 = 95
sub_2 = 89
sub_3 = 85

avg = (sub_1 + sub_2 + sub_3)/3

print(f"Student Average: {avg:.2f}")

'''Q4) Create a function that accepts an account balance and withdrawal amount, 
checks whether sufficient balance exists, and returns the remaining balance or None if the withdrawal is invalid.'''

def withdraw_money(balance, amount):
    if amount <= 0 or amount > balance:
        return None
    return balance - amount


account_balance = int(input("Account Balance: "))
withdrawal_amount = int(input("Withdrawal Amount: "))

remaining_balance = withdraw_money(account_balance, withdrawal_amount)

if remaining_balance is None:
    print("Invalid withdrawal!")
else:
    print(f"Remaining Balance: {remaining_balance}")

'''Q5) Store a product name, price, and availability status in variables, then display their values along with
 their respective data types. Use a Boolean to represent product availability.'''

product_name = input("Enter Product name: ")
product_price = int(input("Enter product price: "))
prod_availability_status = input("Is product available? (yes/no): ").lower() == "yes"

print(f"{product_name} ", type(product_name))
print(f"{product_price} ", type(product_price))
print(f"{prod_availability_status} ", type(prod_availability_status))

'''Q6) Accept a customer's full name and feedback, remove unnecessary spaces, convert the name to title case,
 and print the first and last characters of the cleaned name.'''

customer_name = input("Enter you FUll Name: ")
feedback = input("Enter your Feedback: ")

clear_name = customer_name.strip().title()
clear_feedback = feedback.strip()

print(f"Customer Name: {clear_name}")
print(f"Feedback: {clear_feedback}")
print(f"First character: {clear_name[0]}")
print(f"Last Name: {clear_name[-1]}")

'''Q7) A store has 250 products and receives three shipments of 50, 75, and 100 products.
 Use a function and arithmetic operators to calculate the final inventory and return the result.'''

def calculate_final_stock(initial_stock, shipment_1, shipment_2, shipment_3):
    final_stock = initial_stock + shipment_1 + shipment_2 + shipment_3
    return final_stock


initial_stock = 250

shipment_1 = 50
shipment_2 = 75
shipment_3 = 100

final_stock = calculate_final_stock(
    initial_stock, shipment_1, shipment_2, shipment_3
)

print(f"Final Stock: {final_stock}")

'''Q8) Create a function that accepts a username and password, checks whether both are non-empty,
 and returns True if both are provided or False otherwise.'''

def validate_login(username,password):
    if username != "" and password != "":
        return True
    else:
        return False

username = input("Enter username: ")
password = input("Enter password: ")

login_status = validate_login(username,password)
print(f"Login Status: {login_status}")

'''Q9) Represent a payment amount using a float and a transaction reference using a string,
 then create a function that checks whether the payment amount is positive and returns the transaction status.'''

def process_payment(amount, transaction_reference):
    if amount > 0:
        return f"Payment of {amount:.2f} successful. Transaction ID: {transaction_reference}"
    else:
        return "Payment failed: Invalid amount."

payment_amount = float(input("Enter payment amount: "))
transaction_reference = input("Enter string transaction reference: ")

payment_status = process_payment(payment_amount, transaction_reference)
print(payment_status)

