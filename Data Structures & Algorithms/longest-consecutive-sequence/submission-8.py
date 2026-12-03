class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = len(nums)
        S = set(nums); ans = 0
        for x in nums:
            if x - 1 not in S:
                L = 0
                while x in S:
                    x += 1
                    L += 1
                ans = max(ans, L)
        return ans