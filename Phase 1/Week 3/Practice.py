# sorting deep dive

nums = [3,1,4,1,5,9,2,]
people = [("Asha", 30), ("Ravi", 25), ("Asha", 22)]
people.sort(key=lambda t: (t[0], t[1]))

#Creating tuples

t = (1,2,3)
t2 = 1,2,3
print(t,t2)

e = (6,7)
print(e)

from_iter = (1, 2, 3)
from_str = tuple("abc")
print(from_str)
print(type(from_iter))

#Packacging, Unpackaging & Swapping

point = 2,3      
x,y = point      
x,y = y,x        

print(x)
print(y)
print(point)

print(x,y)

first, middle, last = [1,2,3]
print(first)

# Operations & Methods

t = [1,2,3,4,5]
print(t[3:5])
print(t[3])

print(t + [10])

print(t * 3)

print(10 in t)
print(t.count(5))
print(t.index(4))

t = t[:2] + [50] + t[3:]
print(t)

# Hashable

grid ={}
grid[(0,0)] = "Start"

print(grid[(0,0)])
grid[(1,1)] = "Stop"
grid[(2,3)] = "End"
print(grid)

seen = set()
seen.add((3,4))
print((3,4) in seen)

# Named Tuple

from collections import namedtuple

Student = namedtuple("Student",["name","age","roll_no"])
s = Student("krishna",22,541)

print(s.roll_no)