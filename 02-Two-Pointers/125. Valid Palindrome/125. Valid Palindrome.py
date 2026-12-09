1class Solution:
2    def isPalindrome(self, s: str) -> bool:
3        # Time: O(n) - each pointer moves across the string at most once
4        # Space: O(1) - only two integer pointers, no copy of the string
5        left, right = 0, len(s) - 1
6
7        while left < right:
8            # Skip non-alphanumeric characters on the left (bounds check first)
9            while left < right and not s[left].isalnum():
10                left += 1
11
12            # Skip non-alphanumeric characters on the right
13            while left < right and not s[right].isalnum():
14                right -= 1
15
16            # Compare case-insensitively
17            if s[left].lower() != s[right].lower():
18                return False
19
20            left += 1
21            right -= 1
22
23        return True