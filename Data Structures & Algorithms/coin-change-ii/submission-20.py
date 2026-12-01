from functools import cache
class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        pdp = [0] * (amount + 1)
        pdp[0] = 1
        for i in range(n - 1, -1, -1):
            ndp = [0] * (amount + 1)
            ndp[0] = 1
            for a in range(1, amount + 1):
                ndp[a] = pdp[a]
                if a - coins[i] >= 0:
                    ndp[a] += ndp[a - coins[i]]
            pdp = ndp
        return pdp[amount]