class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        content = set(nums)
        longest = 0

        for i in nums: 
            if i-1 not in content: 
                l = 1
                a = []
                a.append(i)
                while a(-1) + 1 in content:
                    l += 1
                    a.append(a(-1) + 1)
            longest = max(longest, l)
        return longest


        