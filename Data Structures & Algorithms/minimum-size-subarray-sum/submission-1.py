class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        

        def dfs(index, curSum, count):
            if curSum >= target:
                return count
            if index == len(nums):
                return float('inf')

            return dfs(index + 1, curSum + nums[index], count + 1)
        
        res = float('inf')

        for i in range(len(nums)):
            res = min(res, dfs(i, 0, 0))
        return res if res != float('inf') else 0