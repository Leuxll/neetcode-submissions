class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        counter = defaultdict(int)
        for i in range(len(s)):
            sChar, tChar = s[i], t[i]
            counter[sChar] += 1
            counter[tChar] -= 1
        return all([val == 0 for val in counter.values()])