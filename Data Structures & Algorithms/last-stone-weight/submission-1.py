class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []

        for stone in stones:
            heapq.heappush(heap, -stone)
        
        while len(heap) > 1:
            stone1 = -(heapq.heappop(heap))
            stone2 = -(heapq.heappop(heap))

            if stone1 < stone2:
                remStone = stone2 - stone1
                heapq.heappush(heap, -remStone)
            elif stone1 > stone2:
                remStone = stone1 - stone2
                heapq.heappush(heap, -remStone)
        return -(heap[0]) if heap else 0
            