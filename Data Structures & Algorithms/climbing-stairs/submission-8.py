class Solution:
    def climbStairs(self, n: int) -> int:
        mem = {}

        def dfs(i):
            if i > n:
                return 0
            if i == n:
                return 1
            if i in mem:
                return mem[i]
            one = dfs(i + 1)
            two = dfs(i + 2)
            mem[i] = one + two
            return mem[i]
        return dfs(0)