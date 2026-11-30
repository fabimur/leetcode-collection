class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        result = [0] * len(temperatures)
        stack = []

        for i,t in enumerate(temperatures):
            while stack and stack[-1][1] < t:
                result[stack[-1][0]] = i - stack[-1][0]
                stack.pop()
            stack.append([i, t])
            
        return result

        
        