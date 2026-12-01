class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def helper(str):
            return tuple(sorted(str))
        
        strings = {}
        for i in range(len(strs)):
            key = helper(strs[i])
            if key in strings:
                strings[key].append(i)
            else:
                strings[key] = [i]
        
        res = []
        for keys in strings:
            same = []
            for i in strings[keys]:
                same.append(strs[i])
            res.append(same)
        return res
                

        

        