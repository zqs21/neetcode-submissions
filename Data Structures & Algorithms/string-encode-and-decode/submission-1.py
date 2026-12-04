class Solution:

    def encode(self, strs: List[str]) -> str:
        lens = [] #list of all the lengths
        for i in strs:
            lens.append(str(len(i)) + '#' + i)
        res = ''.join(lens)
        return res

    def decode(self, s: str) -> List[str]:
        i = 0
        decoded = []
        
        #  5#Hello5#World
        while i < len(s):
            j = s.index('#', i) + 1
            length = int(s[i:j - 1])
            word = s[j: j + length]
            decoded.append(word)
            i = j + length
        return decoded


        
