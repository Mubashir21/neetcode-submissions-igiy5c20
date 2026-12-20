class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        mem = {}
        target = amount
        amount = 0

        def dfs(amount):
            if amount > target:
                return float('inf')
            if amount == target:
                return 0
            if amount in mem:
                return mem[amount]
            res = float('inf')
            for coin in coins:
                res = min(res, 1 + dfs(amount + coin))
            mem[amount] = res
            return mem[amount]
        res = dfs(0)
        return res if res != float('inf') else -1