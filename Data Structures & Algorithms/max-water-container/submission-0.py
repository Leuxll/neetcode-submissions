class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r, res = 0, len(heights) - 1, 0
        while l < r:
            width = r - l
            minHeight = min(heights[l], heights[r])
            res = max(res, width * minHeight)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return res