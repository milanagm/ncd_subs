class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0 
        r = len(nums) - 1
        pointer = 0
        tries = len(nums)- 1

        while l < r and l > -1 and r < len(nums) and tries > -1: 
            step_size = (r - l) // 2
            pointer = pointer + step_size
            print(step_size, pointer)
            if nums[pointer] < target: 
                l = pointer
            elif nums[pointer] > target:
                r = pointer
            else: 
                return pointer 
            tries -= 1
        
        return -1

