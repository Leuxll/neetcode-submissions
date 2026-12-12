class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        lengths = [str(len(s)) for s in strs]
        return ",".join(lengths) + "," + "#" + "".join(strs)
 
    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        sizes, res, i = [], [], 0
        while s[i] != '#':
            cur = ""
            while s[i] != ',':
                cur += s[i]
                i += 1
            if cur != "": sizes.append(int(cur))
            i += 1
        i += 1
        for sz in sizes:
            res.append(s[i:i + sz])
            i += sz
        return res
