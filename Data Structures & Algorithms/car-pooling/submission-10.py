class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key=lambda x:x[1])
        heap = []
        curCap = 0

        for trip in trips:
            passengers, start, end = trip
            while heap and heap[0][0] <= start:
                _, exitCap = heapq.heappop(heap)
                curCap -= exitCap
            curCap += passengers
            if curCap > capacity:
                return False
            heapq.heappush(heap, (end, passengers))

        return True