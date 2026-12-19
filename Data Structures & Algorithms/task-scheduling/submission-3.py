class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        heap = [-freq for freq in counts.values()]
        heapq.heapify(heap)

        time = 0
        q = deque()

        while heap or q:
            time += 1

            if q and q[0][1] <= time:
                freq, _ = q.popleft()
                heapq.heappush(heap, freq)
            if heap:
                freq = heapq.heappop(heap) + 1

                if freq:
                    q.append((freq, time + n + 1))
        return time
