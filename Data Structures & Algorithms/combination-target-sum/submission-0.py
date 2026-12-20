class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        subsets = [[]]
        for i in nums:
            new = []
            for j in subsets:
                current = j + [i]
                while sum(current) <= target:
                    new.append(current) 
                    current = current + [i]
                # if sum(current) == target:     
            subsets.extend(new)

        for s in subsets: 
            if sum(s) == target: 
                result.append(s)

        return result
            



            
       