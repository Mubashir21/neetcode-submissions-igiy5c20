class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        res = []
        x1, y1 = 0, 0
        for x2, y2 in points:
            distance = (((x1 - x2)**2) + ((y1 - y2)**2))**(1/2)
            heapq.heappush(heap, [distance, x2, y2])
        for _ in range(k):
            distance, x, y = heapq.heappop(heap)
            res.append([x, y])
        return res