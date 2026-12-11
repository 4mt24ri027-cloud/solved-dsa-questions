1class Solution:
2    def lengthOfLongestSubstring(self, s: str) -> int:
3        left = 0
4        max_length = 0
5        char_set = set()
6
7        for right in range(len(s)):
8
9            # Shrink the window until the duplicate is removed
10            while s[right] in char_set:
11                char_set.remove(s[left])
12                left += 1
13
14            # Add the current character to the window
15            char_set.add(s[right])
16
17            # Update the maximum window length
18            max_length = max(max_length, right - left + 1)
19
20        return max_length
21
22
23# Time Complexity: O(n) on average
24# Both pointers traverse the string at most once.
25# Set operations take O(1) time on average.
26
27# Space Complexity: O(min(n, k))
28# The set stores unique characters in the current window.
29# n = length of the string
30# k = number of possible distinct characters