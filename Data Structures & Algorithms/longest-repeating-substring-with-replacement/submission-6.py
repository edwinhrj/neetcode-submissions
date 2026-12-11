class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # sliding window
        # dictionary to keep a "mask" of the characters
        # valid equation: x = freq of all chars other than most freq char < k
        # once that eqn is hit, keep incrementing l
        # x = len of curr substring - freq of most freq char
        from collections import defaultdict
        d, l, res, n = defaultdict(int), 0, 0, len(s)
        for r in range(n):
            d[s[r]] += 1
            while r - l + 1 - max(d.values()) > k:
                d[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res
            