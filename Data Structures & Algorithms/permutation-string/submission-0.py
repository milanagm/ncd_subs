class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        t = set(s1)
        result = []

        for i in range(len(s2)): 
            if s2[i] in t: 
                result.append(s2[i])
            if len(result) >= len(s1):
                if sorted(result) == sorted(s1):
                    return True
                else: 
                    del result[0]

        return False