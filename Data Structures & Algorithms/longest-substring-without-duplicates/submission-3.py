class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        if s == "":
            return 0

        charSet = set()
        charSet.add(s[0])
        l, r = 0, 1
        best = 1
        while r < len(s):
            if s[r] not in charSet:
                charSet.add(s[r])
                r += 1
            else:
                charSet.remove(s[l])
                l += 1
            best = max(best, r - l)
        return best
                