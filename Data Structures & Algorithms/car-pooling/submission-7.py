class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key=lambda x: x[1])

        heap = []
        curCap = 0

        for passengers, start, end in trips:

            # Drop off everyone who has reached their destination
            while heap and heap[0][0] <= start:
                _, count = heapq.heappop(heap)
                curCap -= count

            # Pick up new passengers
            curCap += passengers

            if curCap > capacity:
                return False

            heapq.heappush(heap, (end, passengers))

        return True