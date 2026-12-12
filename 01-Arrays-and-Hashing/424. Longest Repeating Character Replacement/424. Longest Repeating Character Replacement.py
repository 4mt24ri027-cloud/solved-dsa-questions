1class Solution:
2    def characterReplacement(self, s: str, k: int) -> int:
3        freq = {}
4        left = 0
5        max_length = 0
6        max_frequency = 0
7
8        # Expand the window
9        for right in range(len(s)):
10
11            # Update the incoming character's frequency
12            freq[s[right]] = freq.get(s[right], 0) + 1
13
14            # Track the highest frequency encountered so far
15            max_frequency = max(max_frequency, freq[s[right]])
16
17            # Shrink the window when the replacement limit is exceeded
18            while (right - left + 1) - max_frequency > k:
19
20                # Remove the outgoing character from the frequency count
21                freq[s[left]] -= 1
22
23                # Shrink the window
24                left += 1
25
26            # Update the maximum substring length
27            max_length = max(max_length, right - left + 1)
28
29        return max_length
30
31
32# Time Complexity: O(n)
33# Both pointers traverse the string at most once.
34# Maximum frequency is updated in O(1) time.
35
36# Space Complexity: O(1)
37# Dictionary stores at most 26 uppercase English characters.