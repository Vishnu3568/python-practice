# Append is Amortised

import sys
from collections import defaultdict

nums = []
prev = -1
for i in range(17):
    size = sys.getsizeof(nums)
    if size != prev:
        print(f"len = {len(nums):>2} bytes={size}")
        prev = size
    nums.append(i)



'''Q1) Given a list of ints, move every 0 to the end while keeping the relative
 order of non-zeros. Do it in place with O(1) extra space.'''

def move_zeroes(nums):
    pos = 0
    for x in nums:
        if x != 0:
            nums[pos] = x
            pos += 1
    for i in range(pos, len(nums)):
        nums[i] = 0
    return nums

print(move_zeroes([0,1,0,3,12]))

'''Q2) Return the second largest distinct value in a list, or None if it doesn't exist.'''

def second_largest(nums):
    first = second = float('-inf')
    for x in nums:
        if x > first:
            second, first = first, x
        elif first > x > second:
            second = x
    return None if second == float('-inf') else second

print("Second Largest:", second_largest([50,40,33,65,55]))

'''Q3) Rotate nums to the right by k steps in place. Example: [1,2,3,4,5], k=2 → [4,5,1,2,3].'''

def rotate(nums,k):
    n = len(nums)
    k %= n
    nums[:] = nums[-k:] + nums [:-k]
    return nums

def rotate_inplace(nums,k):
    n = len(nums); k %= n
    def rev(l, r):
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1; r -= 1
    rev(0, n-1); rev(0, k-1); rev(k, n-1)
    return nums

print("Rotate: ", rotate([1,2,3,4,5,6,7,8,9,10], 3))
print("Rotate in_placeL ", ([1,2,3,4,5,6,7,8,9,10]))



'''Q4) Merge two ascending lists into one sorted list without using the built-in sort.'''

def merge_sorted(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    out.extend(a[i:])  
    out.extend(b[j:])
    return out

print(merge_sorted([1, 3, 5, 7], [2, 4, 6]))  

'''Q5) Maximum sum of any contiguous subarray (Kadane): Find the largest sum obtainable from a 
contiguous run of elements (at least one element).'''

def max_subarray(nums):
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)  
        best = max(best, cur)
    return best

print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  

'''Q6) Product of array except self (no division): Return an array where out[i] = product of all 
elements except nums[i], in O(n) and without using the division operator.'''

def product_except_self(nums):
    n = len(nums)
    out = [1] * n
    left = 1
    for i in range(n):  
        out[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):  
        out[i] *= right
        right *= nums[i]
    return out

print(product_except_self([1, 2, 3, 4]))  

'''Q7) Group anagrams: Given a list of strings, group the ones that are anagrams of each other.'''

from collections import defaultdict

def group_anagrams(words):
    buckets = defaultdict(list)
    for w in words:
        key = "".join(sorted(w))
        buckets[key].append(w)
    return list(buckets.values())

print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))

'''Q8) Merge overlapping intervals: Given intervals like [[1,3],[2,6],[8,10],[15,18]],
 merge all overlapping ones.'''

def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)  
        else:
            merged.append([start, end])
    return merged

print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))

'''Q9) Two Sum: Given a list of ints and a target, return indices of the
 two numbers that add up to target in O(n) time.'''

def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
    return []

print(two_sum([2, 7, 11, 15], 9))

'''Q10) Remove duplicates from a sorted list in place: Return the count of unique elements and 
modify the front of the list in O(1) extra space.'''

def remove_duplicates(nums):
    if not nums:
        return 0
    pos = 1
    for i in range(1, len(nums)):
        if nums[i] != nums[i - 1]:
            nums[pos] = nums[i]
            pos += 1
    return pos

arr = [1, 1, 2, 2, 3, 4, 4]
k = remove_duplicates(arr)
print(k, arr[:k])


'''Q11) Best time to buy and sell stock: Given daily prices, find the maximum profit
 from one buy followed by one sell in O(n) time.'''

def max_profit(prices):
    min_price = float('inf')
    best = 0
    for p in prices:
        min_price = min(min_price, p)
        best = max(best, p - min_price)
    return best

print(max_profit([7, 1, 5, 3, 6, 4]))


'''Q12) Find the missing number: Given n distinct numbers taken from 0, 1, ..., n,
 find the one missing number in O(n) time and O(1) space.'''

def missing_number(nums):
    n = len(nums)
    expected = n * (n + 1) // 2
    return expected - sum(nums)

print(missing_number([3, 0, 1]))


'''Q13) Majority element: Find the element that appears more than n // 2 times
 using O(1) extra space (Boyer-Moore Voting).'''

def majority_element(nums):
    candidate = None
    count = 0
    for x in nums:
        if count == 0:
            candidate = x
        count += 1 if x == candidate else -1
    return candidate

print(majority_element([2, 2, 1, 1, 1, 2, 2]))


'''Q14) Maximum sum of a subarray of size k (Sliding Window): Find the largest
 sum of any k consecutive elements in O(n) time.'''

def max_sum_k(nums, k):
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best

print(max_sum_k([2, 1, 5, 1, 3, 2], 3))


'''Q15) Intersection of two sorted lists: Return unique elements present in both 
sorted lists using two pointers in O(n + m) time.'''

def intersect_sorted(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            i += 1
        elif a[i] > b[j]:
            j += 1
        else:
            if not out or out[-1] != a[i]:
                out.append(a[i])
            i += 1
            j += 1
    return out

print(intersect_sorted([1, 2, 2, 3, 5], [2, 2, 3, 4, 5]))

'''Q16) Create a list [10, 20, 30, 40, 50]. Append 60, insert 15 at index 1, update the third element
to 99, and remove the value 40. '''

numbers = [10,20,30,40,50]

numbers.append(60)
numbers.insert(1,15)
numbers[2] = 99
numbers.remove(40)

print(numbers)

'''Q2 )Print the first, last, third, and second-last elements.
Also find the index of 47 and count occurrences of 25.'''


numbers = [12,25,38,47,56,69]

print(numbers[0])
print(numbers[-1])
print(numbers[2])
print(numbers[-2])
print(numbers.index(47))
print(numbers.count(25))

'''Q3) Using slicing, print: First four elements, last three elements, elements from index 2 to 6,
# elements at even indices, odd indices, and reversed list.'''

numbers = [10,20,30,40,50,60,70,80,90,100]

print(numbers[:4])
print(numbers[-3:])
print(numbers[2:7])
print(numbers[::2])
print(numbers[1::2])
print(numbers[::-1])

'''Q4) Demonstrate the difference between append(), extend(), and insert().'''

a = [1, 2, 3]
b = [4, 5]

x = a.copy()
x.append(b)
print(x)

y = a.copy()
y.extend(b)
print(y)

z = a.copy()
z.insert(1, b)
print(z)

'''Q5) Remove elements using remove(), pop(), del, and clear().'''

numbers = [10,20,30,20,40,50]

numbers.remove(20)
print(numbers)

print(numbers.pop())

print(numbers.pop(1))

del numbers[0]
print(numbers)

numbers.clear()
print(numbers)

'''Q6) # Create a 3x3 matrix with independent rows. Change the first row's second element to 9.'''

matrix = [[0] * 3 for _ in range(3)]
matrix[0][1] = 9

print(matrix)

'''Q7) Find the second largest distinct element without sorting. '''

def second_largest(numbers):
    first = None
    second = None

    for number in numbers:
        if first is None or number > first:
            second = first
            first = number

        elif number != first and (
            second is None or number > second
        ):
            second = number

    return second

print(second_largest([45,12,89,34,89,67,35]))

'''Q9) # Move all zeros to the end without creating another list.
Preserve the order of non-zero elements.'''

def move_zeroes(numbers):
    position = 0

    for number in numbers:
        if number != 0:
            numbers[position] = number
            position += 1

    for i in range(position, len(numbers)):
        numbers[i] = 0

    return numbers

print(move_zeroes([0,5,0,3,8,0,2,0,7]))

'''Q10) Rotate a list to the right by k positions.'''

def rotate_list(numbers, k):
    if not numbers:
        return numbers

    k = k % len(numbers)

    if k == 0:
        return numbers

    numbers[:] = numbers[-k:] + numbers[:-k]

    return numbers

print(rotate_list([1,2,3,4,5,6,7], 3))
    