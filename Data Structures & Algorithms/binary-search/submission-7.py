class Solution:
    def search(self, nums: List[int], target: int) -> int:
        p = (len(nums) // 2) - 1
        tries = len(nums)
        while tries > 0:
            if nums[p] < target:
                p = p + p // 2 
                tries -= 1
            else: 
                p = p - p // 2 
                tries -= 1
            if nums[p] == target: 
                return p
        return -1
