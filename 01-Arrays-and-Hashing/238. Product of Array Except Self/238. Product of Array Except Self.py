1class Solution:
2    def productExceptSelf(self, nums: list[int]) -> list[int]:
3        # Time: O(n) - two linear passes
4        # Space: O(1) extra - only the output array plus two scalars
5        n = len(nums)
6        answer = [1] * n
7
8        # Pass 1: answer[i] = product of all elements to the left of i
9        left_product = 1
10        for i in range(n):
11            answer[i] = left_product
12            left_product *= nums[i]
13
14        # Pass 2: multiply in the product of all elements to the right of i
15        right_product = 1
16        for i in range(n - 1, -1, -1):
17            answer[i] *= right_product
18            right_product *= nums[i]
19
20        return answer