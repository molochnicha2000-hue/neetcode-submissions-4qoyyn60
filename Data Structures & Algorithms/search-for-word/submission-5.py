class Solution:
    def exist(self, grid: List[List[str]], word: str) -> bool:
        m, n = len(grid), len(grid[0])
        d = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        self.visit = set()

        def dfs(r, c, i):
            if i == len(word) : return True
            self.visit.add((r, c))
            for dr, dc in d:
                nr, nc = dr + r, dc + c
                if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in self.visit and grid[nr][nc] == word[i]:
                    if dfs(nr, nc, i + 1):
                        return True
            self.visit.remove((r, c))
            return False
        for r in range(m):
            for c in range(n):
                if grid[r][c] == word[0]:
                    if dfs(r, c, 1):
                        return True
        return False
            