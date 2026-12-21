class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(index, path, curSum):
            if curSum == target:
                res.append(path.copy())
                return
            if curSum > target or index == len(nums):
                return
            
            path.append(nums[index])
            dfs(index, path, curSum + nums[index])
            path.pop()
            dfs(index + 1, path, curSum)
        dfs(0, [], 0)
        return res