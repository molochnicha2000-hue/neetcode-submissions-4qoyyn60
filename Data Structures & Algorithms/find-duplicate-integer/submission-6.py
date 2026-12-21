class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        f = Counter(nums)
        for x in f.keys():
            if f[x] > 1:
                return x