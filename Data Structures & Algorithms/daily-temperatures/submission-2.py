class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # next greater temperature
        # monotonic decreasing?

        # for elem, add to stack, 
        # while stack, check if top of stack is < elem, if yes
        # then pop out and replace its index in res with diff(elem index, popped elem)

        # store index

        stack, res = [], [0]*len(temperatures)
        for i in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                idx = stack.pop()
                res[idx] = i - idx
            stack.append(i)
        return res