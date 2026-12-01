1from collections import defaultdict
2
3
4class Solution:
5    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
6        # Time:  O(N * K log K) -> N words, each sorted at O(K log K), K = longest word length
7        # Space: O(N * K)       -> dictionary stores every word plus one key per group
8        anagram_groups = defaultdict(list)
9
10        for word in strs:
11            # Anagrams produce identical sorted letters, so this is the group's identity
12            sorted_key = .join(sorted(word))
13            anagram_groups[sorted_key].append(word)
14
15        return list(anagram_groups.values())