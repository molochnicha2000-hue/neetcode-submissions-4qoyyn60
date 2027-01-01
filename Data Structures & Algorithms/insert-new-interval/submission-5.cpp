class Solution {
public:
    vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval) {
        intervals.push_back(newInterval);
        sort(intervals.begin(), intervals.end());
        vector<vector<int>> ans;
        vector<int> prev = intervals[0];
        for (int i = 1; i < intervals.size(); i ++ ) {
            vector<int> cur = intervals[i];
            if (prev[1] < cur[0]) { 
                ans.push_back(prev);
                prev = cur;
            }
            else { 
                prev[1] = max(prev[1], cur[1]);
            }
        }
        ans.push_back(prev);
        return ans;

    }
};
