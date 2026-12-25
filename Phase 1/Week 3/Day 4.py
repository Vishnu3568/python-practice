from collections import Counter, defaultdict


'''Q1) Two Sum — indices that add to a target: Given a list and a target, return the indices of the two numbers that sum to the target in O(n) time.'''

def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i
    return []

print(two_sum([2, 7, 11, 15], 9))


'''Q2) First non-repeating character: Return the first character in a string that appears exactly once, or '_' if none exists.'''

def first_unique(s):
    counts = Counter(s)
    for ch in s:
        if counts[ch] == 1:
            return ch
    return "_"

print(first_unique("consistency"))


'''Q3) Top K frequent elements: Return the k most frequently occurring elements in a list.'''

def top_k(nums, k):
    return [val for val, _ in Counter(nums).most_common(k)]

print(top_k([1, 1, 1, 2, 2, 3], 2))


'''Q4) Group words by their sorted signature (anagram groups): Group a list of words so anagrams land together.'''

def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups[tuple(sorted(w))].append(w)
    return list(groups.values())

print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))


'''Q5) Majority element: Return the element that appears more than n // 2 times using Counter and Boyer-Moore voting.'''

def majority_counter(nums):
    return Counter(nums).most_common(1)[0][0]

def majority_voting(nums):
    count = 0
    candidate = None
    for x in nums:
        if count == 0:
            candidate = x
        count += 1 if x == candidate else -1
    return candidate

print(majority_counter([2, 2, 1, 1, 1, 2, 2]))
print(majority_voting([2, 2, 1, 1, 1, 2, 2]))
