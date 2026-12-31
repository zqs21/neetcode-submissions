class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        p = 0
        if len(s) == 0:
            return True
        for i in t:
            if p < len(s):
                if s[p] == i:
                    p += 1
        return p == len(s)

        