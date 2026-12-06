class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        output = []
        for i in range(0, len(strs[0])):
            for j in range(1, len(strs)):
                if(len(strs[j]) <= i or strs[j][i] != strs[0][i]):
                    return ''.join(output)
            output.append(strs[0][i])
        return ''.join(output)
