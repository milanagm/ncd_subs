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
                while sub[0] != i: 
                    seen.remove(sub[0])
                    del sub[0]
                seen.remove(sub[0])
                del sub[0]
                sub.append(i)
                seen.add(i)
            longest = max(longest, len(sub))

        return longest

       