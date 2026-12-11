class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window, check if curr is in set,
        # while in set, keep shifting l till curr not in set
        # calc length, upd global   
        res, l, n, check = 0, 0, len(s), set()
        for r in range(n):
            while s[r] in check:
                check.remove(s[l])
                l += 1
            check.add(s[r])
            res = max(res, len(check))
        return res