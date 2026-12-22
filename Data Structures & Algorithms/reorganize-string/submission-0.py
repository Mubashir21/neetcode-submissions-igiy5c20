class Solution:
    def reorganizeString(self, s: str) -> str:
        counts = Counter(s)
        heap = [(-freq, letter) for letter, freq in counts.items()]
        heapq.heapify(heap)

        prev = None
        res = []

        while heap or prev:
            if not heap:
                return ""

            freq, char = heapq.heappop(heap)
            res.append(char)
            freq += 1

            if prev:
                heapq.heappush(heap, prev)
                prev = None
            
            if freq:
                prev = (freq, char)

        return "".join(res)
                
