class Solution:
    def isAlphanumeric(self, s: str) -> bool:
        return True if ord('A') <= ord(s) <= ord('Z') or ord('a') <= ord(s) <= ord('z') or ord('0') <= ord(s) <= ord('9') else False

    def isPalindrome(self, s: str) -> bool:
        # 2 pointer
        s = s.lower()
        l, r = 0, len(s) - 1
        while l < r:
            if not self.isAlphanumeric(s[l]):
                l += 1
                continue
            if not self.isAlphanumeric(s[r]):
                r -= 1
                continue
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True