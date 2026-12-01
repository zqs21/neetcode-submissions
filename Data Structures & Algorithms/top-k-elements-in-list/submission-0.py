class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        for i in nums:
            if i in seen:
                seen[i] = seen[i] + 1
            else:
                seen[i] = 1
        
        freqs = sorted(seen.items(), key = lambda x: x[1], reverse = True)
        res = []
        i = 0
        while k != 0:
            res.append(freqs[i][0])
            i += 1
            k -= 1
        return res



        