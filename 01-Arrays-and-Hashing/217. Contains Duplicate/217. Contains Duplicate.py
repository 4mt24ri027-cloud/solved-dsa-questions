1class Solution:
2    def containsDuplicate(self, nums: list[int]) -> bool:
3        seen = set()  # values encountered so far
4
5        for num in nums:
6            if num in seen:       # O(1) average lookup
7                return True       # found a repeat, stop early
8            seen.add(num)         # remember this value
9
10        return False              # no repeats found
11
12        # Time:  O(n) average, one pass with O(1) average set operations
13        # Space: O(n) worst case, when all elements are distinct