class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        l, r = 1, max(bloomDay)

        def canMake(day):
            bouquet = 0
            consecutive = 0

            for bloom in bloomDay:
                if bloom > day:
                    consecutive = 0
                    continue
                consecutive += 1
                if consecutive == k:
                    bouquet += 1
                    consecutive = 0
            return bouquet >= m
        
        flowers = m * k
        if len(bloomDay) < flowers:
            return -1
        
        while l < r:
            mid = (l + r) // 2
            if canMake(mid):
                r = mid
            else:
                l = mid + 1
        return l 