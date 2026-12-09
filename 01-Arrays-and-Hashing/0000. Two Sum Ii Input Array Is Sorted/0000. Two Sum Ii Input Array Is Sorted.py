1class Solution:
2    def twoSum(self, numbers: list[int], target: int) -> list[int]:
3        # Time: O(n) - each pointer moves inward at most n times in total
4        # Space: O(1) - only two integer pointers
5        left, right = 0, len(numbers) - 1
6
7        while left < right:
8            current_sum = numbers[left] + numbers[right]
9
10            if current_sum < target:
11                left += 1        # need a bigger sum: discard the smallest value
12            elif current_sum > target:
13                right -= 1       # need a smaller sum: discard the largest value
14            else:
15                return [left + 1, right + 1]  # 1-indexed answer
16
17        return []  # unreachable: exactly one solution is guaranteed