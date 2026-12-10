1class Solution:
2    # Time Complexity: O(n) - Single traversal using two pointers.
3    # Space Complexity: O(1) - Constant auxiliary space.
4    def maxArea(self, height: list[int]) -> int:
5        max_area = 0
6        left = 0
7        right = len(height) - 1
8
9        while left < right: 
10            current_area = (right - left) * min(height[right], height[left])
11            max_area = max(max_area, current_area)
12
13            #Movinf the limiting factor potentially improve the max area
14            if height[right] < height[left]:
15                right -= 1
16            else:
17                left += 1
18
19        return max_area
20            
21