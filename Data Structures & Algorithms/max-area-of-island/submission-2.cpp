class Solution {
public:
    int maxAreaOfIsland(vector<vector<int>>& grid) {
        int m = grid.size(); int n = grid[0].size();
        vector<vector<int>> visit(m, vector<int>(n, 0));
        int ans = 0;
        for (int r = 0; r < m; r ++ ) {
            for (int c = 0; c < n; c ++ ) {
                if (visit[r][c] == 0 && grid[r][c] == 1){
                    ans = max(ans, dfs(r, c, visit, grid));
                }
            }
        }    
        return ans;
    }
    int dfs(int r, int c, vector<vector<int>>& visit, vector<vector<int>>& grid){
        visit[r][c] = 1;
        int ans = 1;
        vector<pair<int, int>> d = {{1, 0}, {0, 1}, {-1, 0}, {0, -1}};
        for (auto [dr, dc] : d){
            int nr = dr + r; int nc = dc + c;
            if (0 <= nr && nr < grid.size() && 0 <= nc && nc < grid[0].size() && grid[nr][nc] == 1 && visit[nr][nc] == 0){
                ans += dfs(nr, nc, visit, grid);
            }
        }
        return ans;
    }
};
