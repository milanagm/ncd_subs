class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*len(temperatures)

        for i in range(0, len(temperatures)- 1, 1):
            k = 1
            for j in range(i+ 1, len(temperatures), 1): 
                if temperatures[j] > temperatures[i]: 
                    print(temperatures[j] , temperatures[i], k)
                    result[i] = k 
                    break
                k += 1

        return result
