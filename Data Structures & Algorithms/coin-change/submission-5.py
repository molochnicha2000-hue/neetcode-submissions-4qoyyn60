from functools import cache
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        @cache
        def dfs(i, amount):
            if amount < 0 or i == n : return math.inf
            if amount == 0 : return 0
            return min(dfs(i + 1, amount), dfs(i, amount - coins[i]) + 1)
        r = dfs(0, amount)
        dfs.cache_clear()
        return r if r != math.inf else -1