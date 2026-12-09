class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # acxyyg mit k = 2
        letters = set(s)
        longest = 0

        for i in letters: 
            print (i)
            sub_longest= 0
            l = 0 
            r = 0
            c = k
            while r < len(s) and l < len(s):
                if s[r] == i: 
                    r += 1
                else: 
                    if c > 0: 
                        r += 1
                        c -= 1
                    else:
                        if s[l] != i and c < k: 
                            c += 1
                        l += 1     
                        # r += 1      
                sub_longest = r - l
                longest = max(longest, sub_longest)

        return longest