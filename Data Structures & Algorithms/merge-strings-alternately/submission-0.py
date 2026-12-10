class Solution:
    def mergeAlternately(self, w1: str, w2: str) -> str:
        # 2 pointer
        res = ""
        while w1 and w2:
            res += w1[0]
            res += w2[0]
            w1 = w1[1:]
            w2 = w2[1:]
        if w1:
            res += w1
        if w2:
            res += w2
        return res
        
        