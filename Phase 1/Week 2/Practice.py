# Class Practice Problems

#01) Readable large numbers with underscores.

population = 1_400_000_000 
print(population) 
hex_val = 0x_FF_FF 
print(hex_val) 

#02) Number bases: binary, octal, hex.

b = 0b1010 
o = 0o17 
h = 0xFF 
print(b, o, h) 
print(bin(10), oct(15), hex(255))

#03) Rounding. 

print(round(2.5)) 
print(round(3.5)) 
print(round(-2.5)) 
print(round(3.14159, 2)) 
print(round(1250, -2))

#04) Floating-point precision.

a = 0.1 + 0.2
print(a == 0.3) 
print(abs(a - 0.3) < 1e-9) 

#05) Casting to int.

print(int(7.9))
print(int(-7.9)) 
print(int("42"))
#print(int("42.5")) 
print(int(True)) 
print(int("101", 2)) 
print(int("ff", 16))

#06) Casting to float.

print(float(7)) 
print(float("3.14")) 
print(float(" 3.14 ")) 
#print(float("3.14abc"))

#07) Casting to str.

print(str(100)) 
print(str(3.14)) 
print(str(True)) 
print(str([1, 2, 3])) 

#08) Casting to bool.

print(bool(0), bool(1), bool(-5)) 
print(bool(""), bool(" ")) 
print(bool([]), bool([0]))

#09) When casting fails.


try:
    age = int(input("Age: "))
except ValueError:
    print("Please enter a whole number.")

#10) Built-in math helpers: divmod(), abs(), min(), max().

q, r = divmod(29, 4)
print("Quotient:", q, "Remainder:", r)
nums = [4, 9, 1, 7]
print("Min:", min(nums), "Max:", max(nums))
print("Absolute difference:", abs(-8 - 5))

#11) Sum a range of numbers using sum(range(...)).

print("Sum 1 to 100:", sum(range(1, 101)))
print("Sum of even numbers 2 to 20:", sum(range(2, 21, 2)))

#12) Negative int() truncation vs floor division (//).

print(int(-7.9))    # -7 (truncates toward zero)
print(-7.9 // 1)    # -8.0 (floors toward negative infinity)

#13) Fix int("42.5") using two-step casting.

raw = "42.5"
print(int(float(raw)))

#14) Compare int() truncation vs round() on positive and negative floats.

print(int(3.99), round(3.99))
print(int(-3.99), round(-3.99))

#15) Convert binary/hex strings with int(s, base) and convert back.

b_num = int("1101", 2)
h_num = int("2a", 16)
print(b_num, bin(b_num))
print(h_num, hex(h_num))

#16) Check truthy and falsy values with bool().

print(bool(0), bool(0.0), bool(None))
print(bool("0"), bool(" "), bool({}), bool({"a": 1}))

#17) Safe float comparison with a tolerance.

x = 0.1 + 0.1 + 0.1
print(x == 0.3)
print(abs(x - 0.3) < 1e-9)

#18) Safe string-to-int parsing with a fallback default.

raw_score = "95a"
try:
    score = int(raw_score)
except ValueError:
    score = 0
print("Parsed score:", score)

#19) Positive and negative string indexing.

word = "Consistency"
print("First:", word[0], "5th:", word[4], "Last:", word[-1])

#20) Basic slicing: prefix, suffix, and trimming ends.

print(word[:4])
print(word[-3:])
print(word[1:-1])

#21) Extract middle characters of an odd-length string.

text = "Ramaraj"
mid = len(text) // 2
print(text[mid - 1:mid + 2])

#22) Step slicing forward and backward.

letters = "abcdefghij"
print(letters[::2])
print(letters[1::2])
print(letters[::-2])

#23) Reverse a string and check palindrome using slicing.

w = "madam"
print(w[::-1])
print("Is palindrome:", w == w[::-1])

#24) Out-of-range slicing does not raise an error.

short = "Python"
print(short[0:100])
print(short[50:100])   # "" (empty string)

#25) Slice using negative start and negative stop indices.

print(word[-6:-2])

#26) Split an even-length string into two halves.

name = "Vishnu"
half = len(name) // 2
print("First half:", name[:half])
print("Second half:", name[half:])

#27) Reverse only the first 5 characters of a string.

city = "Amsterdam"
print(city[:5][::-1] + city[5:])

#28) Extract domain from an email using find() and slicing.

email = "user@email.com"
print(email[email.find("@") + 1:])

#29) Extract file name and extension using find() and slicing.

filename = "report.pdf"
dot_idx = filename.find(".")
print("Name:", filename[:dot_idx], "Ext:", filename[dot_idx + 1:])

#30) String immutability workaround using slicing and concatenation.

s = "Hello"
new_s = "J" + s[1:]
print(new_s, "| original:", s)

#31) Chain string methods to clean and normalize text.

messy = "   python programming   "
print(messy.strip().title())
print(messy.strip().upper().replace(" ", "_"))

#32) String repetition (*) and augmented concatenation (+=).

divider = "-" * 25
msg = "Py"
msg += "thon"
print(divider)
print(msg)

#33) Join a list of strings into a CSV line and sentence.

fields = ["Vishnu", "21", "Developer"]
print(",".join(fields))
print(" | ".join(fields))

#34) Format a string three ways: f-string, .format(), and %.

person = "Asha"
years = 25
print(f"{person} is {years}")
print("{} is {}".format(person, years))
print("%s is %d" % (person, years))

#35) Reuse values by index and name in .format().

print("{0} is easy. I practice {0} daily.".format("Python"))
print("{lang} version {ver}".format(lang="Python", ver=3))

#36) F-string formatting: decimals, thousands separator, percentage.

pi = 3.14159
pop = 1_250_000
ratio = 0.875
print(f"{pi:.2f}")
print(f"{pop:,}")
print(f"{ratio:.1%}")

#37) Zero-padding (:05d) and forced sign (:+d) in f-strings.

code = 42
delta_pos = 15
delta_neg = -5
print(f"{code:05d}")
print(f"{delta_pos:+d}", f"{delta_neg:+d}")

#38) Align columns in a receipt line using :<, :>, and :^.

print(f"{'Item':<10}{'Qty':^6}{'Price':>10}")
print(f"{'Notebook':<10}{3:^6}{45.5:>10.2f}")

#39) Dynamic width and precision using nested f-string variables.

val = 123.4567
width = 10
prec = 2
print(f"{val:{width}.{prec}f}")

#40) Escape sequences: \t, \n, \", \', and \\.

print("Col1\tCol2\n\"Python\"\t'3.x'")
print("Backslash: \\")

#41) Raw strings to keep backslashes and \n literal.

win_path = r"C:\Users\Vishnu\Documents"
literal = r"Line1\nLine2"
print(win_path)
print(literal)



