class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        l = 0
        r = 0
        longest = 0
        while r < len(s):
            if s[r] not in seen: 
                seen.add(s[r])
            else: 
                while s[l] != s[r]:
                    #print("here:", s[l])
                    seen.remove(s[l])
                    l += 1
                l+= 1
            #print(r, s[r], l)
            r += 1
            longest = max(longest, r - l )

        return longest





        