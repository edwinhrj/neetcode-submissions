class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        from collections import defaultdict
        ds, dt = defaultdict(int), defaultdict(int)
        
        for char in s:
            ds[char] += 1
        for char in t:
            dt[char] += 1
        
        for k, v in dt.items():
            if ds[k] != v:
                return k