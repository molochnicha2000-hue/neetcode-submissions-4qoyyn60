class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        A = []
        ans = []
        def dfs(i):
            if i == n:
                ans.append(A[:])
                return
            A.append(nums[i])
            dfs(i + 1)
            A.pop()
            dfs(i + 1)
        dfs(0)
        return ans