class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        uniqueNums = set(nums)
        res = 0
        for i in uniqueNums:
            best = 0 
            while (i + best) in uniqueNums:
                best += 1
            res = max(res, best)
        return res