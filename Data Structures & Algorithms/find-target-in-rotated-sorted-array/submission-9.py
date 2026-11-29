class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] > nums[-1]:
                l = m + 1
            else:
                r = m
        pivot = l
        
        def f(l, r):
            while l <= r:
                m = (l + r) // 2
                if nums[m] == target : return m
                if nums[m] > target:
                    r = m - 1
                else:
                    l = m + 1
            return -1
        left, right = f(0, pivot - 1), f(pivot, n - 1)
        if left != -1 : return left
        if right != -1 : return right
        return -1