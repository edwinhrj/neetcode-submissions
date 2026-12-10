class Solution:
    def longestCommonPrefix(self, s: List[str]) -> str:
        res = ""
        for j in range(len(s[0])):
            char = s[0][j]
            for i in range(len(s)):
                if j >= len(s[i]) or char != s[i][j]:
                    return res
            res += char
        return res
                
