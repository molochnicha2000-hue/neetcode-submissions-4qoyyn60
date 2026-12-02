from functools import cache
class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s3) != (len(s1) + len(s2)) : return False
        n1, n2, n3 = len(s1), len(s2), len(s3)

        @cache
        def dfs(i, j, diff):
            if abs(diff) > 1 : return False
            i3 = i + j
            if i3 == n3 : 
                return True      
            for i1 in range(i, n1):
                if s1[i1] != s3[i3 + (i1 - i)]:
                    break
                if dfs(i1 + 1, j, diff + 1) : 
                    return True

            for j1 in range(j, n2):
                if s2[j1] != s3[i3 + (j1 - j)]:
                    break
                if dfs(i, j1 + 1, diff - 1):
                    return True
            return False
        ans = dfs(0, 0, 0)
        dfs.cache_clear()
        return ans
