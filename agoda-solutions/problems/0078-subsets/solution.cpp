class Solution1 {
    private: 
    vector<vector<int>> ans;
    
    void my_subset(vector<int>& nums, int index){
        if(nums.size() == index){
            ans.push_back({});
            return;
        }
            my_subset(nums, index+1);
            vector<vector<int>> temp(ans.begin(), ans.end());
            for(auto n :temp){
                n.insert(n.begin(), nums[index]);
                ans.push_back(n);
            }
            return;
        }
    
    public:
    vector<vector<int>> subsets(vector<int>& nums) {
        my_subset(nums, 0);
        return ans;
    }
};

/*
## Problem

Generate every possible subset of a list of unique integers.

## Algorithm

The active `Solution::subsets` method uses depth-first search with backtracking:

1. Save the current `output` as a valid subset.
2. Try every unused index from `index` onward.
3. Append a value, recurse, then remove it.

The class also contains two alternate subset implementations, but the public
`subsets` method uses the final backtracking version.

## Complexity

- Time: `O(n * 2^n)` to create all subsets
- Space: `O(n)` recursion depth, excluding the answer

## Dry Run: `[1, 2, 3]`

Initial state: `output = []`, `index = 0`.

| Step | Decision | `output` |
|---|---|---|
| Start | Save current subset | `[]` |
| Index `0` | Append `1`, recurse | `[1]`; also process deeper choices |
| Index `1` | Append `2` | `[1, 2]`, then `[1, 2, 3]` |
| Backtrack | Remove `2`, try `3` | `[1, 3]` |
| Backtrack index `0` | Remove `1`, try `2` | `[2]`, `[2, 3]` |
| Finish | Try `3` alone | `[3]` |

Final result:
`[[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]`.

## Example

For `[1, 2, 3]`, the method generates:
`[]`, `[1]`, `[1,2]`, `[1,2,3]`, `[1,3]`, `[2]`, `[2,3]`, `[3]`.

## Edge Cases

- `[]` produces `[[]]`.
- `[1]` produces `[[],[1]]`.
*/


class Solution2 {
    private: 
    vector<vector<int>> ans;
    
    void my_subset(vector<int>& nums, int index, vector<int>& output){
        if(nums.size() == index){
            ans.push_back(output);
            return;
        }
        my_subset(nums, index+1, output);
        output.push_back(nums[index]);
        my_subset(nums, index+1, output);
        output.pop_back();
        return;
        }
    
    public:
    vector<vector<int>> subsets1(vector<int>& nums) {
        vector<int> output = {};
        my_subset(nums, 0, output);
        return ans;
    }
};


class Solution {
    private: 
    vector<vector<int>> ans;
    
    void my_subset(vector<int>& nums, int index, vector<int>& output){
        ans.push_back(output);
        for(int i = index; i< nums.size(); i++){
            output.push_back(nums[i]);
            my_subset(nums, i+1, output);
            output.pop_back();
        }
        }
    
    public:
    vector<vector<int>> subsets(vector<int>& nums) {
        vector<int> output = {};
        my_subset(nums, 0, output);
        return ans;
    }
};

