class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for word in strs:
            groups[self.getTupleHash(word)].append(word)
        return list(groups.values())


    

    def getTupleHash(self, word: str) -> tuple:
        counter = [0] * 26
        for char in word:
            i = ord(char) - ord('a')
            counter[i] += 1
        return tuple(counter)