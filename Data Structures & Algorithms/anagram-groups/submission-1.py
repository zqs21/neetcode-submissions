class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def helper(str):
            return tuple(sorted(str))
        
        strings = {}
        for i in strs:
            key = helper(i)
            if key in strings:
                strings[key].append(i)
            else:
                strings[key] = [i]
        
        res = []
        for key in strings:
            res.append(strings[key])
        return res
                

        

        