class Solution:
    def minDeletions(self, s: str) -> int:
        counts = Counter(s)
        heap = []
        for freq in counts.values():
            heap.append(-freq)
        heapq.heapify(heap)

        holes = {}
        res = 0
        for i in range(len(heap)):
            freq = -(heapq.heappop(heap))
            while freq > 0:
                if freq not in holes:
                    holes[freq] = True
                    break
                res += 1
                freq -= 1
        return res
            