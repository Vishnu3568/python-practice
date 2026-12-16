# Arithmetic, assignment & ternary

#Q1) Compute 17 // 5 and 17 % 5.

print(17 // 5)
print(17 % 5)

#Q2) Use += then //= to transform x=20 step by step.

x = 20
x += 10
print("After += 10:", x)
x //= 4
print("After //= 4:", x)

#Q3) Write a ternary to pick the larger of two numbers.

a = 15
b = 25
larger = a if a > b else b
print(larger)

#Q4) Write a ternary for 'even'/'odd' from n%2.

n = 14
parity = 'even' if n % 2 == 0 else 'odd'
print(parity)

#Q5) Write a nested ternary for positive/negative/zero.

n = -3
sign = 'positive' if n > 0 else ('negative' if n < 0 else 'zero')
print(sign)

#Q6) Rewrite a ternary as a full if/else block.

a = 15
b = 25
if a > b:
    larger = a
else:
    larger = b
print(larger)

#Q7) Explain when NOT to use a ternary.

"""Ans: Avoid a ternary when the logic involves multiple statements, side effects, or deeply nested conditions—use a standard if/elif/else block for readability."""

#Q8) Compute 2**8 and explain what ** does.

print(2 ** 8)

"""Ans: 256 — ** is the exponentiation operator, raising the left operand (2) to the power of the right operand (8)."""

# Comparison & logical

#Q9) Evaluate 7 == 7.0 and explain the result.

print(7 == 7.0)

"""Ans: True — == compares numeric values across types, and 7 and 7.0 are equal in value."""

#Q10) Evaluate 5 != 5.

print(5 != 5)

#Q11) Check if a number is between 1 and 100 with and.

n = 45
print(1 <= n and n <= 100)

#Q12) Rewrite the above using a chained comparison.

n = 45
print(1 <= n <= 100)

#Q13) Predict 0 and 5, then 3 and 5.

print(0 and 5)
print(3 and 5)

"""Ans: 0, then 5 — `and` short-circuits and returns the first falsy value (0), or the last value (5) if all operands are truthy."""

#Q14) Predict '' or 'default'.

print('' or 'default')

#Ans: 'default' ('' is falsy, so `or` returns the second operand)

#Q15) Predict 'hi' or 'x'.

print('hi' or 'x')

#Ans: 'hi' ('hi' is truthy, so `or` short-circuits and returns it immediately)

#Q16) Use or to supply a fallback for an empty username.

name = ''
username = name or 'Guest'
print(username)

#Q17) Evaluate not (5 > 3).

print(not (5 > 3))

#Q18) Combine three conditions with and/or for a login check.

has_user = True
has_pwd = False
is_admin = True

can_login = (has_user and has_pwd) or is_admin
print(can_login)

# Identity, membership & bitwise

#Q19) Show two equal lists are not the same object with is.

a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)
print(a is b)

#Q20) Explain why we use is None instead of == None.

"""Ans: None is a singleton object in Python. `is None` checks object identity directly (faster and cannot be overridden by custom __eq__ methods)."""

#Q21) Check if 5 is in [1,2,3,4,5].

nums = [1, 2, 3, 4, 5]
print(5 in nums)

#Q22) Check if 'z' is not in 'hello'.

s = 'hello'
print('z' not in s)

#Q23) Compute 6 & 3 and explain in binary.

print(6 & 3)

"""Ans: 6 is 0110 and 3 is 0011 in binary. Bitwise AND (&) yields 1 only where both bits are 1: 0110 & 0011 = 0010 = 2."""

#Q24) Compute 6 | 3 and explain in binary.

print(6 | 3)

"""Ans: 6 is 0110 and 3 is 0011 in binary. Bitwise OR (|) yields 1 where either bit is 1: 0110 | 0011 = 0111 = 7."""

#Q25) Compute 6 ^ 3.

print(6 ^ 3)

#Q26) Compute 4 << 2 and relate it to multiplication.

print(4 << 2)

"""Ans: 16 — shifting left by 2 bits is equivalent to multiplying by 2**2 (4 * 4 = 16)."""

#Q27) Compute 20 >> 2 and relate it to division.

print(20 >> 2)

"""Ans: 5 — shifting right by 2 bits is equivalent to floor division by 2**2 (20 // 4 = 5)."""

#Q28) Explain the difference between & (bitwise) and and (logical).

"""Ans: & performs bit-level AND on integers (evaluating both operands and returning an int), while `and` performs short-circuit boolean logic (returning the first falsy value or the last value)."""

#Q29) Check membership of a substring 'gram' in 'Programming'.

s = 'Programming'
print('gram' in s)

#Q30) Use is to compare two variables pointing to the same object.

a = [1, 2, 3]
b = a
print(a is b)
