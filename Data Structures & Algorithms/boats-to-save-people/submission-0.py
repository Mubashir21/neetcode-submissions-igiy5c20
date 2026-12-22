class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        l, r = (len(people) // 2) + (len(people) % 2), len(people)
        
        def canFit(boats):
            boatsNeeded = 0
            l, r = 0, len(people) - 1

            while l <= r:
                if l != r:
                    combinedWeight = people[l] + people[r]
                else:
                    combinedWeight = people[l]
                if combinedWeight > limit:
                    r -= 1
                else:
                    l += 1
                    r -= 1
                boatsNeeded += 1
            return boatsNeeded <= boats

        while l < r:
            mid = (l + r) // 2
            if canFit(mid):
                r = mid
            else:
                l = mid + 1
        return l