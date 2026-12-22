class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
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
        return boatsNeeded
