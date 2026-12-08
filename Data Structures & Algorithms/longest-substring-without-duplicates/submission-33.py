class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        seen = set()
        sub = []
        for i in s:
            if i not in seen: 
                sub.append(i)
                seen.add(i)
            else:
                while i in sub: 
                    del sub[0]
                sub.append(i)

            longest = max(longest, len(sub))

        return longest

       