class Solution:
    def search(self, nums: List[int], target: int) -> int:
        p = len(nums) // 2
        sprung= len(nums) // 2
        tries = len(nums)

        while tries > 0 and p > -1 and p < len(nums):
            sprung = (sprung + 1)// 2
            if nums[p] < target:
                p = min(p + sprung, len(nums) -1)
                tries -= 1
            elif nums[p] > target: 
                p = max(p - sprung, 0)
                tries -= 1
            if nums[p] == target: 
                return p
        return -1
