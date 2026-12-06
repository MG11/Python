class Solution {
public:
    vector<vector<int>> generate(int numRows) {
        vector<vector<int>> v(numRows, vector<int>(1,1));
        
        for(int i = 1; i <numRows; i++){
            for(int j = 1;j<=i ; j++){
               int value = (v[i].back()*(i - j +1))/j;
               v[i].push_back(value);
            }
        }
        return v;
    }
};
