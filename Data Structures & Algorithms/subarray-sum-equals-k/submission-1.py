class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curSum = 0
        seen = {0:1}
        res = 0

        for num in nums:
            curSum += num
            
            diff = curSum - k
            res += seen.get(diff, 0)
            seen[curSum] = seen.get(curSum, 0) + 1
        return res