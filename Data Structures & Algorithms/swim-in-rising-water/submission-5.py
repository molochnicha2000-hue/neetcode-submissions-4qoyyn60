class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        d = [(-1, 0), (0, -1), (1, 0), (0, 1)]

        h = [(grid[0][0], 0, 0)]
        visit = [[math.inf] * n for _ in range(m)]
        visit[0][0] = grid[0][0]
        while len(h) > 0:
            time, r, c = heapq.heappop(h)
            if visit[r][c] != time : continue
            if r == m - 1 and c == n - 1 : return time
            for dr, dc in d:
                nr, nc = dr + r, dc + c
                if 0 <= nr < m and 0 <= nc < n:
                    nt = max(time, grid[nr][nc])
                    if visit[nr][nc] > nt:
                        visit[nr][nc] = nt
                        heapq.heappush(h, (nt, nr, nc))