class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0 
        r = len(nums) - 1
        pointer = min( 0, (r - l) // 2)

        while l <= r: 
            if nums[pointer] < target: 
                l = pointer + 1
                step_size = min(1, (r - l) // 2)
                pointer = pointer + step_size
            elif nums[pointer] > target:
                r = pointer -1
                step_size = min(1, (r - l) // 2)
                pointer = pointer - step_size
            else: 
                return pointer 
        
        return -1

