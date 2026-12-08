class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        t = set(s1)
        sub = []
        l = 0

        while l < len(s2):
            if s2[l] not in t: 
                l += 1
            else: 
                sub.append(s2[l])
                n = 0
                while s2[l + n] in t: 
                    n += 1
                    sub.append(s2[l + n])
                    if len(sub) == len(s1):
                        if sorted(sub) == sorted(s1): 
                            return True
                        else: 
                            del sub[0]
                if len(sub) == len(s1):
                        if sorted(sub) == sorted(s1): 
                            return True
                        else: 
                            del sub[0]
                elif len(sub) < len(s1):
                    sub = []
                    l = l + n
        return False
            
       

