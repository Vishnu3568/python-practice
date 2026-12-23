'''Q1) Return min, max and average together: Write one function that returns the minimum, maximum, and average of a list as a single value.'''

def stats(nums):
    return min(nums), max(nums), sum(nums) / len(nums)

lo, hi, avg = stats([4, 8, 15, 16, 23, 42])
print(lo, hi, avg)


'''Q2) Sort records by multiple fields: Given (name, marks, age) tuples,
 sort by marks descending, breaking ties by age ascending, then by name ascending.'''

records = [
    ("Ravi", 88, 21),
    ("Asha", 92, 20),
    ("Kiran", 88, 19),
    ("Sam", 92, 22),
]
records.sort(key=lambda r: (-r[1], r[2], r[0]))  

for r in records:
    print(r)
    


'''Q3) Count unique coordinate points: Given a list of (x, y) points (some repeated),
 count how many distinct points there are.'''

def unique_points(points):
    return len(set(points))  

pts = [(1, 2), (3, 4), (1, 2), (5, 6), (3, 4)]
print(unique_points(pts))  


'''Q4) Extended tuple unpacking (*rest): Given sorted scores [95, 88, 82, 79, 71],
 unpack the top score, middle scores, and lowest score in one statement.'''

top, *middle, lowest = [95, 88, 82, 79, 71]
print(top, middle, lowest)


'''Q5) Zip and unzip tuple pairs: Pair names and marks into (name, mark)
 tuples using zip(), then unzip them back into separate tuples.'''

names = ["Asha", "Ravi", "Kiran"]
marks = [92, 88, 85]
paired = list(zip(names, marks))
print(paired)

unzipped_names, unzipped_marks = zip(*paired)
print(unzipped_names, unzipped_marks)


'''Q6) Tuples as dictionary keys: Count how many times each (row, col) coordinate 
is visited using a dictionary keyed by tuples.'''

def count_visits(coords):
    freq = {}
    for pt in coords:
        freq[pt] = freq.get(pt, 0) + 1
    return freq

print(count_visits([(0, 1), (2, 3), (0, 1), (1, 1), (2, 3), (0, 1)]))


'''Q7) Closest point to the origin: Given a list of (x, y) coordinate tuples,
 return the point closest to (0, 0).'''

def closest_to_origin(points):
    return min(points, key=lambda p: p[0] ** 2 + p[1] ** 2)

print(closest_to_origin([(3, 4), (1, -1), (2, 2), (0, 5)]))


'''Q8) Deduplicate tuples preserving order: Remove duplicate (x, y) tuples 
from a list while keeping their original order of first appearance.'''

def dedup_preserve_order(items):
    seen = set()
    out = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out

print(dedup_preserve_order([(1, 2), (3, 4), (1, 2), (5, 0), (3, 4)]))


'''Q9) Namedtuple for readable records: Use collections.namedtuple to store 
Student(name, marks, age) records and find the top scorer by attribute name.'''

from collections import namedtuple

Student = namedtuple("Student", ["name", "marks", "age"])
students = [Student("Ravi", 88, 21), Student("Asha", 92, 20), Student("Kiran", 88, 19)]
top_student = max(students, key=lambda s: s.marks)
print(top_student.name, top_student.marks)


'''Q10) Single-element tuple & mutable element trap: Show why (5) vs (5,)
 differ in type, and how a mutable list inside a tuple can still be modified.'''

single_int = (5)
single_tuple = (5,)
print(type(single_int), type(single_tuple))

t = (1, [2, 3])
t[1].append(4)
print(t)

