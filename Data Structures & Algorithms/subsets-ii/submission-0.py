class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # backtracking
        # dfs, have a check = list(set) to check for duplicate soln
        # at each solution, check w check, then append if have

        res, check, solution = [], [], []

        def dfs(i):
            # base case should be at each recurse just check 
            # if in check, else append to soln + append to check
            if i == len(nums):
                if sorted(solution) not in check:
                    res.append(solution.copy())
                    check.append(sorted(solution))
                return
            
            # add i elem
            solution.append(nums[i])
            dfs(i + 1)

            # else backtrack the latest element
            solution.pop()
            dfs(i + 1)
        
        dfs(0)
        return res