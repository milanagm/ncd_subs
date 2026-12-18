class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        current = []
        longest = 0

        for i in s: 
            if i in seen: 
                if current:
                    while current[0] != i: 
                        del current[0]
                seen.remove(i)
                #del current[0]
            else: 
                current.append(i)
                seen.add(i)
            longest = max(longest, len(current))
        
        return longest