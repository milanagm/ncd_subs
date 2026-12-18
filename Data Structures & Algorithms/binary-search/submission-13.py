class Solution:
    def search(self, nums: List[int], target: int) -> int:
        p = (len(nums) // 2) # - 1
        print(p, nums[p])
        tries = len(nums)
        while tries > 0 and p > -1 and p < len(nums):
            if nums[p] < target:
                p = p + p // 2 
                tries -= 1
            elif nums[p] > target: 
                p = p // 2 
                tries -= 1
                print(p - p // 2)
            if nums[p] == target: 
                return p
        return -1
