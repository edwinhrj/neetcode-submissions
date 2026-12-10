class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # stack
        stk = []
        for o in operations:
            if o == '+':
                s, f = stk.pop(), stk.pop()
                stk.append(int(f))
                stk.append(int(s))
                stk.append(int(s)+int(f))
            elif o == 'D':
                f = stk.pop()
                stk.append(int(f))
                stk.append(int(f)*2)
            elif o == 'C':
                stk.pop()
            else:
                stk.append(int(o))
        return sum(stk)