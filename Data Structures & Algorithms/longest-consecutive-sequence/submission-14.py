class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        check = set(nums)
        res = 0

        for num in nums:
            if num - 1 not in check:
                cur = num
                tmp = 0
                while cur in check:
                    cur += 1
                    tmp += 1
                res = max(res, tmp)
        return res