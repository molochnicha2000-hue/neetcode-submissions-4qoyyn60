class Solution:
    def largestRectangleArea(self, arr: List[int]) -> int:
        n = len(arr); st = []; ans = 0
        for i, x in enumerate(arr):
            ni = i
            while st and st[-1][0] >= x:
                val, j = st.pop()
                ans = max(ans, (i - j) * val)
                ni = j
            st.append((x, ni))
        
        while st:
            val, j = st.pop()
            ans = max(ans, (n - j) * val)
        return ans