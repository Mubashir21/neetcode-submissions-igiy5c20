class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        
        def canShip(maxWeight):
            daysNeeded = 1
            curweight = 0

            for weight in weights:
                if curweight + weight > maxWeight:
                    curweight = 0
                    daysNeeded += 1
                curweight += weight
            print(daysNeeded)
            return daysNeeded <= days
        
        l, r = max(weights), sum(weights)

        while l < r:
            mid = (l + r) // 2
            
            if canShip(mid):
                r = mid
            else:
                l = mid + 1
        return l
