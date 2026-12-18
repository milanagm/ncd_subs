class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0 
        r = len(nums)
        pointer = 0

        while l <= r and pointer < len(nums) and pointer > -1: 
            step_size = (r - l) // 2
            pointer = pointer + step_size
            print(step_size, pointer)
            if nums[pointer] < target: 
                l = pointer
            elif nums[pointer] > target:
                r = pointer
            else: 
                return pointer 
        
        return -1

