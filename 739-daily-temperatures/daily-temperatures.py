class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        result = [0]*len(temperatures)
        for i in range(len(temperatures)):
            while len(stack) and temperatures[stack[-1]] < temperatures[i]:
                position = stack[-1]
                stack.pop()
                result[position] = i - position
            stack.append(i)
        return result