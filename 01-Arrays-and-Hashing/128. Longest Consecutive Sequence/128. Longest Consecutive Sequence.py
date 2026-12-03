1class Solution:
2    def longestConsecutive(self, nums: list[int]) -> int:
3        # Time: O(n) average, Space: O(n)
4        unique_nums = set(nums)  # fast lookup, removes duplicates
5        longest_length = 0       # stays 0 for empty input
6
7        for num in unique_nums:
8            # Only start counting at the first element of a run
9            if num - 1 not in unique_nums:
10                current_length = 1
11
12                # Extend the run while the next number exists
13                while num + current_length in unique_nums:
14                    current_length += 1
15
16                longest_length = max(longest_length, current_length)
17
18        return longest_length