class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # sort
        s_nums = list(sorted(set(nums)))

        # search
        s_i = None
        l = 0 
        r = len(nums) - 1 
        while l <= r:
            mid = (r + l) // 2 
            if s_nums[mid] < target: 
                l = mid + 1
            elif s_nums[mid] > target: 
                r = mid - 1
            else: 
                s_i = mid
                break

        if s_i == None: return -1 

        for i in range(len(nums)): 
            if nums[i] == target: 
                return i

        
        