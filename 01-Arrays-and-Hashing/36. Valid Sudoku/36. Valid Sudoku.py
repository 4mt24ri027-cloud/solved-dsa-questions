1class Solution:
2    def isValidSudoku(self, board: list[list[str]]) -> bool:
3        # Time:  O(1) -> fixed 9x9 grid, 81 cells (O(n^2) for an n x n generalization)
4        # Space: O(1) -> at most 81 digits stored across the 27 sets
5        rows = [set() for _ in range(9)]
6        cols = [set() for _ in range(9)]
7        boxes = [set() for _ in range(9)]
8
9        for r in range(9):
10            for c in range(9):
11                digit = board[r][c]
12
13                # Empty cells impose no constraint
14                if digit == .:
15                    continue
16
17                # Map (r, c) to its 3x3 box, numbered 0..8 left-to-right, top-to-bottom
18                box_idx = (r // 3) * 3 + (c // 3)
19
20                # Any repeat in a row, column or box makes the board invalid
21                if (digit in rows[r]
22                        or digit in cols[c]
23                        or digit in boxes[box_idx]):
24                    return False
25
26                rows[r].add(digit)
27                cols[c].add(digit)
28                boxes[box_idx].add(digit)
29
30        return True