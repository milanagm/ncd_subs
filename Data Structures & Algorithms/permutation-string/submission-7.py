class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        w = len(s1)
        l = 0
        r = w 
        while r <= len(s2): 
            print(r)
            if sorted(s2[l:r]) == sorted(s1): 
                print(sorted(s2[l:r]))
                print(sorted(s1))
                return True
            l += 1
            r += 1
        
        return False

       