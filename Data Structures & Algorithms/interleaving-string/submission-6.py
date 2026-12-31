from functools import cache
class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n = len(s1); m = len(s2); K = len(s3)
        if n + m != K : return False

        @cache
        def dfs(i, j, count):
            if abs(count) > 1 : return False
            if i + j == K : return True
            
            for i2 in range(i, n):
                if s1[i2] != s3[i + j + (i2 - i)]:
                    break
                if dfs(i2 + 1, j, count + 1):
                    return True
            
            for j2 in range(j, m):
                if s2[j2] != s3[i + j + (j2 - j)]:
                    break
                if dfs(i, j2 + 1, count - 1):
                    return True
            return False
        ans = dfs(0, 0, 0)
        dfs.cache_clear()
        return ans