class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # use dict
        from collections import defaultdict
        d1, d2 = defaultdict(int), defaultdict(int)
        for i in s:
            d1[i] += 1
        for i in t:
            d2[i] += 1
        return True if d1 == d2 else False