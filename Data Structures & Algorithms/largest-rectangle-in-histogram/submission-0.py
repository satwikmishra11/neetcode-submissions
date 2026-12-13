from typing import List

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  # stores indices; heights at these indices are increasing
        max_area = 0
        # Append a sentinel 0 to flush the stack at the end
        heights = heights + [0]

        for i, h in enumerate(heights):
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                # Left boundary: index at new stack top (or -1 if empty)
                # Right boundary: current index i
                width = i - (stack[-1] if stack else -1) - 1
                max_area = max(max_area, height * width)
            stack.append(i)

        return max_area