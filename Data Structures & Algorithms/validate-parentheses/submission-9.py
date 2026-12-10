class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        for c in s:
            if c in ['(', '{', '[']:
                stk.append(c)
            else:
                if not stk:
                    return False
                o = stk.pop()
                if c == ')' and o != '(':
                    return False
                if c == ']' and o != '[':
                    return False
                if c == '}' and o != '{':
                    return False
        return True if not stk else False
