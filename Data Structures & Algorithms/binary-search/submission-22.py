class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0 
        r = len(nums)
        pointer = 0

        while l <= r and pointer < len(nums) and pointer > -1: 
            step_size = (r - l) // 2
            pointer = pointer + step_size
            if nums[pointer] < target: 
                l = pointer +1 
            elif nums[pointer] > target:
                r = pointer +1
            else: 
                return pointer 
        
        return -1

