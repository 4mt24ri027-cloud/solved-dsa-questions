1class Solution:
2    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
3        # Time:  O(N) -> one pass to count, one to fill buckets, one to read them back
4        # Space: O(N) -> the dict plus N + 1 buckets
5        count = {}
6        for num in nums:
7            count[num] = count.get(num, 0) + 1
8
9        # buckets[i] holds every number that appears exactly i times
10        buckets = [[] for _ in range(len(nums) + 1)]
11        for num, freq in count.items():
12            buckets[freq].append(num)
13
14        result = []
15        # Walk from the highest frequency down to 1
16        for freq in range(len(nums), 0, -1):
17            for num in buckets[freq]:
18                result.append(num)
19                if len(result) == k:
20                    return result
21
22        return result