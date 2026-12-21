class Solution:
    def minDeletions(self, s: str) -> int:
        counts = Counter(s)

        holes = set()
        res = 0
        for freq in counts.values():
            while freq > 0:
                if freq not in holes:
                    holes.add(freq)
                    break
                res += 1
                freq -= 1
        return res
            