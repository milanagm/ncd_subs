class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        for i in range(len(s)): 
            s_l = 1
            c = k 
            n = 1
            while i+n < int(len(s)): 
                if s[i+n] != s[i]: 
                    if c > 0: 
                        c -= 1 
                    else: 
                        break
                s_l += 1
                n += 1

            longest = max(longest, s_l)
        return longest

      