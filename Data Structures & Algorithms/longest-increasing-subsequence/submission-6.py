from functools import cache
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        @cache
        def dfs(i, j):
            if i == n : return 0
            best = dfs(i + 1, j)
            if j == -1:
                best = max(best, 1 + dfs(i + 1, i))
            else:
                if nums[i] > nums[j]:
                    best = max(best, 1 + dfs(i + 1, i))
            return best
        r = dfs(0, -1)
        dfs.cache_clear()
        return r