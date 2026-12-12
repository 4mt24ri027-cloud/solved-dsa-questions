1class Solution:
2    def checkInclusion(self, s1: str, s2: str) -> bool:
3
4        m, n = len(s1), len(s2)
5
6        # A permutation cannot exist if s1 is longer than s2
7        if m > n:
8            return False
9
10        freq_s1 = {}
11        freq_s2 = {}
12
13        # Build frequency dictionaries for s1 and the first window
14        for i in range(m):
15            freq_s1[s1[i]] = freq_s1.get(s1[i], 0) + 1
16            freq_s2[s2[i]] = freq_s2.get(s2[i], 0) + 1
17
18        # Check the first window
19        if freq_s1 == freq_s2:
20            return True
21
22        left = 0
23
24        # Slide the fixed-size window
25        for right in range(m, n):
26
27            # Add the incoming character
28            freq_s2[s2[right]] = freq_s2.get(s2[right], 0) + 1
29
30            # Remove the outgoing character
31            freq_s2[s2[left]] -= 1
32
33            # Delete characters with zero frequency
34            if freq_s2[s2[left]] == 0:
35                del freq_s2[s2[left]]
36
37            # Move the left pointer
38            left += 1
39
40            # Check whether the current window is a permutation
41            if freq_s1 == freq_s2:
42                return True
43
44        return False
45
46
47# Time Complexity: O(m + n)
48# Building dictionaries takes O(m).
49# Sliding the window takes O(n - m).
50# Dictionary comparison takes at most O(26), which is constant.
51
52# Auxiliary Space Complexity: O(1)
53# Both dictionaries contain at most 26 lowercase letters.