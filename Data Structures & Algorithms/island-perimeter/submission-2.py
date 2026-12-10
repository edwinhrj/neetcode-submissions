class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        # jsut loop thru and for each point + 4, if got right pt - 2, down pt - 2 (math go think about it)
        res = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    res += 4
                    if r + 1 < len(grid) and grid[r + 1][c]: # down
                        res -= 2
                    if c + 1 < len(grid[0]) and grid[r][c + 1]: # right
                        res -= 2
        return res
