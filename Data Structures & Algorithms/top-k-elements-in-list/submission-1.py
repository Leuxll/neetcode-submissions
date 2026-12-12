class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = defaultdict(int)
        for num in nums:
            counter[num] += 1
        return [item[0] for item in heapq.nlargest(k, counter.items(), key=lambda x : x[1])]