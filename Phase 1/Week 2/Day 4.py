# String methods

#Q1) Strip whitespace from ' hi ' and print the result with quotes visible.

s = ' hi '
print(repr(s.strip()))

#Q2) Convert 'Hello World' to lowercase and uppercase.

s = 'Hello World'
print(s.lower())
print(s.upper())

#Q3) Title-case the sentence 'the quick brown fox'.

s = 'the quick brown fox'
print(s.title())

#Q4) Capitalize only the first letter of 'python programming'.

s = 'python programming'
print(s.capitalize())

#Q5) Count how many times 'a' appears in 'banana'.

s = 'banana'
print(s.count('a'))

#Q6) Find the index of 'na' in 'banana'.

s = 'banana'
print(s.find('na'))

#Q7) Check if 'banana' starts with 'ban' and ends with 'na'.

s = 'banana'
print(s.startswith('ban'))
print(s.endswith('na'))

#Q8) Explain the difference between find() and index() on a miss.

s = 'banana'
print(s.find('xyz'))

"""Ans: When a substring is not found, find() returns -1, whereas index() raises a ValueError."""

#Q9) Split '2024-01-15' into year, month, day.

s = '2024-01-15'
year, month, day = s.split('-')
print(year, month, day)

#Q10) Split 'a,b,,c' and explain the empty string in the result.

s = 'a,b,,c'
print(s.split(','))

"""Ans: ['a', 'b', '', 'c'] — when a delimiter is passed to split(','), consecutive commas produce an empty string '' between them."""

#Q11) Split ' a b ' with no argument; explain the result.

s = ' a b '
print(s.split())

"""Ans: ['a', 'b'] — calling split() with no argument splits on runs of whitespace and ignores leading/trailing whitespace, so no empty strings appear."""

#Q12) Join ['2024','01','15'] back with hyphens.

parts = ['2024', '01', '15']
print('-'.join(parts))

#Q13) Replace all 'l' with 'L' in 'Hello'.

s = 'Hello'
print(s.replace('l', 'L'))

#Q14) Replace only the first 'l' in 'Hello'.

s = 'Hello'
print(s.replace('l', 'L', 1))

#Q15) Check if '42' is all digits.

s = '42'
print(s.isdigit())

#Q16) Check if 'abc123' is alphanumeric.

s = 'abc123'
print(s.isalnum())

#Q17) Zero-pad '9' to 4 digits.

s = '9'
print(s.zfill(4))

#Q18) Left-justify 'hi' in a width-6 field with dashes.

s = 'hi'
print(s.ljust(6, '-'))

#Q19) Center 'hi' in a width-8 field with dots.

s = 'hi'
print(s.center(8, '.'))

#Q20) Strip only 'x' characters from 'xxhixx'.

s = 'xxhixx'
print(s.strip('x'))

# Booleans

#Q21) Show True is a subtype of int with isinstance().

print(isinstance(True, int))

#Q22) Compute True + True + False.

print(True + True + False)

#Q23) Use a chained comparison to check 0 < x < 100.

x = 50
print(0 < x < 100)

#Q24) List all 9 falsy values in Python.

falsy_values = [0, 0.0, 0j, '', [], (), {}, set(), None]
print([bool(v) for v in falsy_values])

"""Ans: The 9 falsy values (besides False itself) are: 0, 0.0, 0j, '', [], (), {}, set(), and None."""

#Q25) Explain why bool('False') is True.

print(bool('False'))

"""Ans: Any non-empty string is truthy in Python. Because 'False' is not empty, bool('False') evaluates to True."""

#Q26) Predict type(5 == 5).

print(type(5 == 5))

#Ans: <class 'bool'>

#Q27) Count how many values in [3,-1,0,'',None,'x'] are truthy.

values = [3, -1, 0, '', None, 'x']
truthy_count = sum(bool(v) for v in values)
print(truthy_count)

#Q28) Write a chained comparison for a valid percentage (0-100).

p = 85
print(0 <= p <= 100)
