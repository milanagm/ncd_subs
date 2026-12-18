class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*len(temperatures)
        stack = []

        for i in range(0, len(temperatures), 1):
            while stack:
                if temperatures[i] > temperatures[stack[-1]]:
                    result[stack[-1]] = i - stack[-1]  
                    del stack[-1] 
                else:
                    break
            stack.append(i)

        return result
