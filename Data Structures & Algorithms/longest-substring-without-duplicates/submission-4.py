class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        f = Counter(); l = 0; ans = 0
        for i, x in enumerate(s):
            f[x] += 1
            while f[x] > 1:
                f[s[l]] -= 1
                l += 1
            ans = max(ans, i - l + 1)
        return ans
