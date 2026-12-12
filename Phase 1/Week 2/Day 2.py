#Q1) Index the first and last character of 'Consistency'.

s = "Consistence"

print(s[0])
print(s[-1])

#Q2) Get the 5th character (index 4) of 'Programming'.

s ='Programming'

print(s[4])

#Q3) Slice the first 4 characters of 'Consistency'.

s = 'Consistency'

print(s[:4])

#Q4)Slice the last 3 characters of 'Consistency'. 

s = 'Consistency'

print(s[-3:])

#Q5) Slice everything except the last 2 characters

s = 'Consistency'

print(s[:-2])

#Q6) Slice characters from index 2 to 7. 

s = 'Consistency'

print(s[2:8])

#Q7) Get every 2nd character of 'Consistency'. 

s = 'Consistency'

print(s[::2])

#Q8) Reverse the string 'Python' using slicing. 

s='Python'

print(s[::-1])

#Q9) Check if 'Consistency' is a palindrome using slicing. 

s = "Consistency"

print(s == s[::-1])

#Q10) Slice with an out-of-range stop; explain why no error occurs. 

s = "Python"
print(s[0:100])
"""Python automatically adjusts an out-of-range slice boundary to the string's length.
 Therefore, it doesn't produce an error"""

 #Q11) Extract the middle 3 characters of a 7-character string. 

s = "Ramaraj"
print(s[2:5])

#Q12) Get the domain from 'user@email.com' using slicing/find. 

s = "user@email.com"
domain = s[s.find('@') + 1:]

print(domain)

#Q13) Print every 3rd character of 'abcdefghij'. 

s = 'abcdefghij'
print(s[::3])

#Q14) Reverse only the first 5 characters of a string. 

s = "Amsterdam"
print(s[:5][::-1] + s[5:])

#Q15) Extract the file extension from 'report.pdf'. 

s = "report.pdf"
extension = s[s.find('.') + 1:]

print(extension)

#Q16) Slice a string using a negative start and negative stop. 

s = 'Consistency'
print(s[-6:-2])

#Q17) Get the first half and second half of an even-length string. 

s = "Vishnu"
mid = len(s) // 2

print(s[:mid])
print(s[mid:])

#Q18) Predict s[100:200] for a 5-character string s. 

s = 'Hurry'
print(s[100:200])

"Ans: It gives empty, no error"

#Q19) Reverse a string in steps of 2 using [::-2]. 

s = "Redemption"
print(s[::-2])

#Q20) Write a slice that extracts every character except the first and last. 

s = "Python"
print(s[1:-1])

#Q21) Write a one-line check for whether a string reads the same forwards and backwards. 

word = "madam"
is_palindrome = word == word[::-1]

print(is_palindrome)