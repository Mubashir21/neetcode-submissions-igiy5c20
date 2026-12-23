class Solution:
    def minimumRounds(self, tasks: List[int]) -> int:
        counts = Counter(tasks)
        res = 0
        for freq in counts.values():
            if freq == 1:
                return -1
            while freq:
                if freq == 4 or freq == 2:
                    freq -= 2
                else:
                    freq -= 3
                res += 1
        return res