class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = defaultdict(int)
        for num in nums:
            counter[num] += 1

        topK = heapq.nlargest(k, counter.items(), key=lambda x : x[1])
        topKNum = [item[0] for item in topK]
        return topKNum