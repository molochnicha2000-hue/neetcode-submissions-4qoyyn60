class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        n = len(nums)
        f = Counter(nums)
        for x in sorted(f, reverse = True):
            k -= f[x]
            if k <= 0:
                return x
        