1class Solution:
2    # Time Complexity: O(n) - Each pointer moves inward.
3    # Space Complexity: O(1) - Constant auxiliary space.
4    def trap(self, height: list[int]) -> int:
5        left = 0
6        right = len(height) - 1
7        max_left = 0
8        max_right = 0
9        total_water = 0
10
11        while left < right:
12            max_left = max(max_left, height[left])
13            max_right = max(max_right, height[right])
14
15            # Process the side with the smaller running maximum because
16            # undiscovered taller boundaries cannot change its water level.
17            if max_left < max_right:
18                total_water += max_left - height[left]
19                left += 1
20            else:
21                total_water += max_right - height[right]
22                right -= 1
23
24        return total_water