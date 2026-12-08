class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        s_n = sorted(nums)
        counter = {}

        for i in nums: 
            counter[i] = counter[i].get(i, 0) + 1
        
        results = []
        for i in range(0, k, 1): 
            a = max(counter, key= counter.get) 
            results.append(a)
            del counter[a]

        return result


       