class Solution {
public:
    vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval) {
        vector<vector<int>> ans;
        int i = 0;
        for(int i = 0; i<intervals.size(); i++){
            if(intervals[i][0] <= newInterval[0]){
                ans.push_back(intervals[i]);
            }
            else break;
        }
        cout<<ans.size();
        if(ans.size() && ans.back()[1] >= newInterval[0]){
                ans[ans.size() - 1][1] = max(newInterval[1], ans.back()[1]);
            }else{
                ans.push_back(newInterval);
        }
        for(int j = i; j<intervals.size(); j++){
            if(ans.back()[1] >= intervals[j][0]){
                ans[ans.size() - 1][1] = max(intervals[j][1], ans.back()[1]);
            }else{
                ans.push_back(intervals[j]);
            }
        }
        return ans;
    }
};
