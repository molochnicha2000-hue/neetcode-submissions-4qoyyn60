class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        S = set(nums)
        ans = 0
        for x in S:
            if x - 1 not in S:
                cur = 0
                while x + cur in S:
                    cur += 1
                ans = max(ans, cur)
        return ans
