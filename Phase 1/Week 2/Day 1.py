#Q1) Write 2,500,000 using underscores for readability. 

num = 2_500_000
print(num)

#Q2) Convert 0b1111 to decimal by hand, then check with bin(). 

num = 0b1111
print(num)
print(bin(num))

#Q3) Write 200 in binary, octal, and hex using bin/oct/hex. 

n = 200

print(bin(n))
print(oct(n))
print(hex(n))

#Q4) Predict round(4.5) and round(5.5). 

num1 = 4.5
num2 = 5.5

print(round(num1))
print(round(num2))

#Q5) Round 3.14159 to 3 decimal places. 

num = 3.14159
print(round(num, 3))

#Q6) Round 2500 to the nearest thousand using round(). 

num = 2500
print(round(num, -3))

#Q7) Explain why 0.1+0.2==0.3 is False. 


print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)

#Q8) Write a safe float comparison using abs() and a tolerance. 

a = 0.1 + 0.2
b = 0.3

print(abs(a - b) < 1e-9)

#Q9) Use divmod(29,4) and explain both returned values. 

result = divmod(29, 4)
print(result)

#10) Find the max and min of [4,9,1,7] without sorting. 

numbers = [4, 9, 1, 7]

print(max(numbers))
print(min(numbers))

#Q11) Compute the absolute difference between -8 and 5. 

print(abs(-8 - 5))

#Q12) Sum the numbers 1 to 100 using sum(range(...)). 

total = sum(range(1, 101))
print(total)

#Q13) Cast 9.99 to an int and explain the result. 

num = int(9.99)
print(num)

#Q14) Cast -9.99 to an int and explain the result. 

num = int(-9.99)
print(num)

#Q15) Cast the string '17' to an int. 

num = int('17')
print(num)
print(type(num))

#Q16) Explain why int('17.0') raises an error. 

"""num = int('17.0')
print(num)"""

#Q17) Fix int('17.0') to work. 

num = int(float('17.0'))
print(num)

#Q18) Cast True and False to int. 

print(int(True))
print(int(False))


#Q19) Parse '101' as binary using int(). 

num = int('101', 2)
print(num)

#Q20) Parse 'ff' as hexadecimal using int(). 

num = int('ff', 16)
print(num)

#Q21) Cast 7 to a float and to a string. 

num = 7

print(float(num))
print(str(num))

#Q22) Cast a list [1,2,3] to a string; what do you get?

numbers = [1, 2, 3]

result = str(numbers)
print(result)

#Q23) Predict bool(' '), bool(''), bool([0]), bool([]). 

print(bool(' '))
print(bool(""))
print(bool([0]))
print(bool([]))

#Q24) Wrap int(input()) in a try/except to catch bad input. 

try:
    age = int(input("Enter your age: "))
    print(age)
except ValueError:
    print("Invalid input. Please enter a whole number.")

#Q25) Explain the difference between int(-7.9) and -7.9//1. 

print(int(-7.9))
print(-7.9 // 1)

#Q26) Cast 3.999999 to int and to round(); compare. 

num = 3.999999

print(int(num))
print(round(num))

#Q27) A program should read an age and double it, but must not crash on bad input.

raw = input("Enter your age: ")
try:
    age = int    (raw)
    print(f"Double your age is {age * 2}")
except ValueError:
    print(f"'{raw}' is not a valid whole number.")


