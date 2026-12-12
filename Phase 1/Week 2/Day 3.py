#Q1) Explain why s[0]='J' raises a TypeError. 
"""
s = "Hello"
s[0] = 'J'
print(s)

Ans: Strings are immutable we cannot change individual characters of an existing string.
"""

#Q2) Build 'Jello' from 'Hello' without mutating in place. 

s = "Hello"
result = 'J' + s[1:]

print(result)

#Q3) Strip whitespace then uppercase a padded string in one chain. 

s = "  hello python  "
print(s.strip().upper())

#Q4) Concatenate first and last name with a space. 

first = "Vishnu"
last = "Vardhan"
full_name = first + " " + last

print(full_name)

#Q5) Build a 30-character divider line of hyphens. 

line = "-" * 30
print(line)

#Q6) Join ['red','green','blue'] with commas. 

colors = ['red', 'green', 'blue']
result = ','.join(colors)

print(result)

#Q7) Explain why join() is preferred over += in a loop. 

words = ["Python", "is", "easy"]
result = " ".join(words)

print(result)

#Q8) Build a CSV line from a list of field strings. 

fields = ["Vishnu", "21", "Developer"]
csv_line = ",".join(fields)

print(csv_line)

#Q9) Use += to build 'Python' from 'Py' and 'thon'. 

msg = "Py"
msg += "thon"

print(msg)

#10) Fix 'Score: ' + 90 using str() or an f-string. 

score = 90
print("Score: " + str(score))

#Q11) Build 'Asha is 25' three ways: f-string, .format(), %. 

#Method 1
name = "Asha"
age = 25

print(f"{name} is {age}")

#Method 2
name1 = "Asha"
age2 = 25

print("{} is {}".format(name1, age2))

#Method 3
name = "Asha"
age = 25

print("%s is %d" % (name, age))

#Q12) Format 3.14159 to 1 decimal place with an f-string. 

x = 3.14159
print(f"{x:.1f}")

#Q13) Format 1000000 with thousands separators. 

num = 1000000
print(f"{num:,}")

#Q14) Pad the number 7 to 4 digits with leading zeros. 

num = 7
print(f"{num:04d}")

#Q15) Format 0.5 as a percentage with no decimals. 

num = 0.5
print(f"{num:.0%}")

#Q16) Right-align 'hi' in a field of width 10. 

s = "hi"
print(f"{s:>10}")

#Q17) Reuse the same value twice with .format() by index. 

x = "Python"
print("{0} is Simple. I code in {0}.".format(x))

#Q18) Build a % formatted string with %s and %d. 

name = "Vishnu"
age = 21

print("%s is %d years old" % (name, age))

#Q19) Print a string containing an escaped tab and newline. 

print("Name\tAge\nVishnu\t21")

#Q20) Print a Windows path using a raw string. 

path = r"C:\Users\Vishnu"

print(path)

#Q21) Print a string containing both single and double quotes. 

text = "She said \"It's Python!\""
print(text)

#Q22) Explain what \\ produces in a normal string. 

"""Ans: A single backslash is an escape character in Python. 
To display an actual backslash, we use two backslashes."""

#Q23) Build a formatted receipt line: item, qty, price aligned. 

item = "Pen"
qty = 2
price = 10.50

print(f"{item:<10}{qty:>6}{price:>10.2f}")

#Q24) Format -5 with a forced + or - sign using :+d. 

num = -5
print(f"{num:+d}")

#Q25) Print a raw string that intentionally keeps \n literal. 

text = r"line1\nline2"
print(text)

#Q26) Combine an f-string with a nested format spec variable. 

x = 3.14159
width = 8

print(f"{x:{width}.2f}")