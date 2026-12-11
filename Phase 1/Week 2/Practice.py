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


