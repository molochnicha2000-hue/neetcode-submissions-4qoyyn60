class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = []
        def dfs(A, mask):
            if len(A) == n:
                ans.append(A)
                return
            for i in range(n):
                if mask & (1 << i) == 0:
                    dfs(A + [nums[i]], mask | (1 << i))
        dfs([], 0)
        return ans
