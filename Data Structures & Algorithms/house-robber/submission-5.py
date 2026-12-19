class Solution:
    def rob(self, nums: List[int]) -> int:
        mem = {}
        size = len(nums) - 1

        def dfs(house):
            if house > size:
                return 0
            if house == size:
                return nums[house]
            if house in mem:
                return mem[house]
            rob = nums[house] + dfs(house + 2)
            skip = dfs(house + 1)
            best = max(rob, skip)
            mem[house] = best
            return best
        return dfs(0)