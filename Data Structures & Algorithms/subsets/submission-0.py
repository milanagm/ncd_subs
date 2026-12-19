class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [[]]
        for i in nums: 
            neue = []
            for j in result: 
                current = j + [i]
                neue.append(current)
            result.extend(neue)
        return result
        