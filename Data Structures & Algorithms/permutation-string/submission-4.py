class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        t = set(s1)
        sub = []
        r = 0

        for l in range(len(s2)): 
            if s2[l] not in t: 
                l += 1
                continue
            else: 
                r = l + 1
                sub.append(s2[l])
                while s2[r] in t: 
                    sub.append(s2[r])
                    r += 1
            print(sub)
            if len(sub) == len(s1):
                    if sorted(sub) == sorted(s1): 
                        return True
                    else: 
                        sub = []
                        
        return False
            
       

