class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # sort
        s_nums = list(sorted(set(nums)))

        # search
        s_i = None
        l = 0 
        r = len(nums) - 1 
        tries = len(nums)
        while l < r and tries > 0:
            mid = (r - l) // 2 
            print(mid)
            if s_nums[mid] < target: 
                l = mid + 1
                tries -= 1
            elif s_nums[mid] > target: 
                r = mid - 1
                tries -= 1
            else: 
                s_i = mid
                break

        if s_i == None: return -1 

        # index richtig verschieben 
        diff = nums[0] - s_nums[s_i]
        if diff == 0: 
            return s_i 
        else: 
            return len(nums) - diff 

        
        