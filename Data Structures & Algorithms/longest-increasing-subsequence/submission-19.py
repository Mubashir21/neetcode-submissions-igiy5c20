class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        mem = {}

        def dfs(index):
            if index in mem:
                return mem[index]

            res = 1
            for i in range(index + 1, len(nums)):
                if nums[i] > nums[index]:
                    res = max(res, 1 + dfs(i))
            mem[index] = res
            return res
        ans = 0
        for i in range(len(nums)):
            ans = max(ans, dfs(i))
        return ans