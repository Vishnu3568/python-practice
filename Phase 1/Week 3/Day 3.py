'''Q1) Remove duplicates, keep first-seen order: De-duplicate a list while 
preserving the order in which each element first appeared.'''

def dedup_ordered(nums):
    seen = set()
    out = []
    for x in nums:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out

print(dedup_ordered([3, 1, 3, 2, 1, 4]))

'''Q2) Two-array intersection and union: Given two lists, return 
their common elements and their combined unique elements.'''

def intersect_union(a, b):
    sa, sb = set(a), set(b)
    return sorted(sa & sb), sorted(sa | sb)

common, combined = intersect_union([1, 2, 2, 3], [2, 3, 4])
print(common)
print(combined)

'''Q3) Check if two strings are anagrams: Return True if two strings use
 exactly the same letters with the same counts.'''

from collections import Counter

def is_anagram(a, b):
    return Counter(a) == Counter(b)

print(is_anagram("listen", "silent"))
print(is_anagram("aab", "abb"))

'''Q4) Longest run of consecutive numbers: Given an unsorted list,
 find the length of the longest run of consecutive integers in O(n) time.'''

def longest_consecutive(nums):
    s = set(nums)
    best = 0
    for x in s:
        if x - 1 not in s:
            length = 1
            while x + length in s:
                length += 1
            best = max(best, length)
    return best

print(longest_consecutive([100, 4, 200, 1, 3, 2]))


'''Q5) Symmetric difference and difference: Given two lists a and b, return sorted elements in only one list and elements only in a.'''

def symmetric_and_diff(a, b):
    sa, sb = set(a), set(b)
    return sorted(sa ^ sb), sorted(sa - sb)

only_one, only_a = symmetric_and_diff([1, 2, 3, 4], [3, 4, 5, 6])
print(only_one)
print(only_a)


'''Q6) Contains duplicate: Return True if any value appears at least twice in a list in O(n) time.'''

def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False

print(contains_duplicate([1, 2, 3, 1]))
print(contains_duplicate([1, 2, 3, 4]))


'''Q7) Find all missing numbers: Given n integers in the range 1..n (with duplicates), return all missing numbers in sorted order.'''

def find_missing_nums(nums):
    full = set(range(1, len(nums) + 1))
    return sorted(full - set(nums))

print(find_missing_nums([4, 3, 2, 7, 8, 2, 3, 1]))


'''Q8) Check if a sentence is a pangram: Return True if every letter a-z appears at least once using sets.'''

def is_pangram(sentence):
    alphabet = set("abcdefghijklmnopqrstuvwxyz")
    return alphabet <= set(sentence.lower())

print(is_pangram("The quick brown fox jumps over a lazy dog"))
print(is_pangram("Hello Python"))


'''Q9) Common characters across all words: Given a list of words, return characters present in every word (including duplicates).'''

def common_chars_all(words):
    shared = Counter(words[0])
    for w in words[1:]:
        shared &= Counter(w)
    return sorted(shared.elements())

print(common_chars_all(["bella", "label", "roller"]))


'''Q10) Disjoint lists check: Return True if two lists have no elements in common using set.isdisjoint().'''

def are_disjoint(a, b):
    return set(a).isdisjoint(b)

print(are_disjoint([1, 2, 3], [4, 5, 6]))
print(are_disjoint([1, 2, 3], [3, 4, 5]))


'''Q11) Pair with difference k: Given a list of ints and k >= 0, return True if any pair of distinct indices has abs(a - b) == k in O(n) time.'''

def has_pair_with_diff(nums, k):
    seen = set()
    for x in nums:
        if (x - k) in seen or (x + k) in seen:
            return True
        seen.add(x)
    return False

print(has_pair_with_diff([1, 5, 3, 4, 2], 2))
print(has_pair_with_diff([1, 2, 3], 5))


'''Q12) Longest substring without repeating characters: Return the length of the longest unique-character substring using a sliding window and a set.'''

def longest_unique_window(s):
    window = set()
    left = 0
    best = 0
    for right, ch in enumerate(s):
        while ch in window:
            window.remove(s[left])
            left += 1
        window.add(ch)
        best = max(best, right - left + 1)
    return best

print(longest_unique_window("abcabcbb"))
print(longest_unique_window("bbbbb"))


'''Q5) Symmetric difference and difference: Given two lists a and b,
 return sorted elements in only one list and elements only in a.'''

def symmetric_and_diff(a, b):
    sa, sb = set(a), set(b)
    return sorted(sa ^ sb), sorted(sa - sb)

only_one, only_a = symmetric_and_diff([1, 2, 3, 4], [3, 4, 5, 6])
print(only_one)
print(only_a)


'''Q6) Contains duplicate: Return True if any value appears at least twice in a list in O(n) time.'''

def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False

print(contains_duplicate([1, 2, 3, 1]))
print(contains_duplicate([1, 2, 3, 4]))

'''Q7) Find all missing numbers: Given n integers in the range 1..n 
(with duplicates), return all missing numbers in sorted order.'''

def find_missing_nums(nums):
    full = set(range(1, len(nums) + 1))
    return sorted(full - set(nums))

print(find_missing_nums([4, 3, 2, 7, 8, 2, 3, 1]))


'''Q8) Check if a sentence is a pangram: Return True if every letter 
a-z appears at least once using sets.'''

def is_pangram(sentence):
    alphabet = set("abcdefghijklmnopqrstuvwxyz")
    return alphabet <= set(sentence.lower())

print(is_pangram("The quick brown fox jumps over a lazy dog"))
print(is_pangram("Hello Python"))


'''Q9) Common characters across all words: Given a list of words,
 return characters present in every word (including duplicates).'''

def common_chars_all(words):
    shared = Counter(words[0])
    for w in words[1:]:
        shared &= Counter(w)
    return sorted(shared.elements())

print(common_chars_all(["bella", "label", "roller"]))

'''Q10) Disjoint lists check: Return True if two lists have no elements in common using set.isdisjoint().'''

def are_disjoint(a, b):
    return set(a).isdisjoint(b)

print(are_disjoint([1, 2, 3], [4, 5, 6]))
print(are_disjoint([1, 2, 3], [3, 4, 5]))

'''Q11) Pair with difference k: Given a list of ints and k >= 0, 
return True if any pair of distinct indices has abs(a - b) == k in O(n) time.'''

def has_pair_with_diff(nums, k):
    seen = set()
    for x in nums:
        if (x - k) in seen or (x + k) in seen:
            return True
        seen.add(x)
    return False

print(has_pair_with_diff([1, 5, 3, 4, 2], 2))
print(has_pair_with_diff([1, 2, 3], 5))

'''Q12) Longest substring without repeating characters: Return the 
length of the longest unique-character substring using a sliding window and a set.'''

def longest_unique_window(s):
    window = set()
    left = 0
    best = 0
    for right, ch in enumerate(s):
        while ch in window:
            window.remove(s[left])
            left += 1
        window.add(ch)
        best = max(best, right - left + 1)
    return best

print(longest_unique_window("abcabcbb"))
print(longest_unique_window("bbbbb"))
