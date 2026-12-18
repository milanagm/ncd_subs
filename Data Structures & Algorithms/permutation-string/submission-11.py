class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(set(s2)) < len(set(s1)): 
            return False
        
        if len(s1) == 0: 
            return True

        l = 0
        r = len(s1) - 1 # fixed window
        while r < len(s2):
            #print(sorted(s2[l:r+1]), sorted(s1))
            if sorted(s2[l:r+1]) == sorted(s1): 
                return True
            l += 1
            r += 1
        return False

        

     