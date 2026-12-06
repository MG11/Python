class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        result = []
        for c in range(len(matrix[0])):
            oneData = []
            for r in range(len(matrix)):
                oneData.append(matrix[r][c])
            result.append(oneData)       
        return result
