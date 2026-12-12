class Solution:
    def isValid(self, s: str) -> bool:
        # stack
        stack, d = [], {"]": "[", ")": "(", "}": "{"}
        for i in s:
            if i in d.values():
                stack.append(i)
            else:
                if stack and d[i] == stack[-1]:
                    stack.pop()
                    continue
                else:
                    return False
        return True if not stack else False