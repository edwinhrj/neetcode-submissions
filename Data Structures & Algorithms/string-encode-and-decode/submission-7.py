class Solution:

    def encode(self, strs: List[str]) -> str:
        # 'Hello', 'World' -> 5#Hello5#World
        res = ''
        for s in strs:
            res += str(len(s))
            res += '#'
            res += s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        while s:
            count = ''
            for i in range(len(s)):
                if s[i] != '#':
                    count += s[i]

                else:
                    count = int(count)
                    string = s[i + 1:i + 1 + count]
                    res.append(string)
                    s = s[i + 1 + count:]
                    break

        return res
            
                
