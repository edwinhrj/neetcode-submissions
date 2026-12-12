class Solution:
    def compareDict(self, d1, d2):
        for k, v in d2.items():
            if k in d1 and d1[k] >= v:
                continue
            else:
                return False
        return True

    def minWindow(self, s: str, t: str) -> str:
        # sliding window
        if len(t) > len(s):
            return ""
        l, d1, d2, i, j = 0, defaultdict(int), defaultdict(int), 0, len(s)
        for c in t:
            d2[c] += 1

        for r in range(len(s)):
            d1[s[r]] += 1

            # if all char in t is within s,
            while self.compareDict(d1, d2):

                # record updated least substring
                if r - l <= j - i: # first valid r - l will always be smaller than j - i since j starts at len(s) instead of len(s) - 1
                    i, j = l, r
                
                # increment l 
                d1[s[l]] -= 1
                l += 1

        return s[i:j + 1] if j != len(s) else ""
        # if j is still equal to len(s), means while loop was never accessed

