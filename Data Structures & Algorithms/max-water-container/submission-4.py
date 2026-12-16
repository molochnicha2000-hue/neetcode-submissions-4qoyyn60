class Solution:
    def maxArea(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        l, r = 0, n - 1
        while l < r:
            cur = min(nums[r], nums[l]) * (r - l)
            ans = max(ans, cur)
            if nums[r] > nums[l]:
                l += 1
            else:
                r -= 1
        return ans