class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        counts = Counter(arr)
        heap = [(count, num) for num, count in counts.items()]
        heapq.heapify(heap)

        while k:
            freq, num = heapq.heappop(heap)
            freq -= 1
            if freq:
                heapq.heappush(heap, (freq, num))
            k -= 1
        return len(heap)