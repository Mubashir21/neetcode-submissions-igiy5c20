class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        freq = Counter(nums)
        res = []

        for key, val in freq.items():
            heapq.heappush(heap, (-val, key))
        for _ in range(k):
            res.append(heapq.heappop(heap)[1])
        return res