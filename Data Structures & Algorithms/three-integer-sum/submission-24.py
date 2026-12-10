class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        s_nums = sorted(nums)
        result = []
        for i in range(len(nums)): 
            l =  i + 1
            r = len(nums) - 1
            while l < r: 
                if (s_nums[i] + s_nums[l] + s_nums[r]) == 0: 
                    if i != l and i != r and l != r: 
                        if ([s_nums[i] , s_nums[l] , s_nums[r]]) not in result:
                            result.append([s_nums[i] , s_nums[l] , s_nums[r]])
                    l += 1
                    r -= 1
                elif (s_nums[i] + s_nums[l] + s_nums[r]) < 0:
                    l += 1
                else: 
                    r -= 1   
        return result