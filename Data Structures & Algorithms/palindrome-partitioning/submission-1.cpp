class Solution {
public:
    vector<vector<string>> partition(string s) {
        int n = s.length();
        vector<vector<int>> dp(n, vector<int>(n, 0));
        for (int i = n - 1; i >= 0; i--){
            for (int j = i; j < n; j++){
                dp[i][j] = (s[i] == s[j]) && (j - i <= 1 || dp[i + 1][j - 1]);
            }
        }
        vector<vector<string>> ans;
        auto dfs = [&](auto&& self, int l, vector<string>& A) -> void{
            if (l == n) {
                ans.push_back(A);
                return;
            }
            for (int r = l; r < n; r++){
                if (dp[l][r]){
                    A.push_back(s.substr(l, r - l + 1));
                    self(self, r + 1, A);
                    A.pop_back();
                }
            }

        };
        vector<string> A;
        dfs(dfs, 0, A);
        return ans;
    }
};
