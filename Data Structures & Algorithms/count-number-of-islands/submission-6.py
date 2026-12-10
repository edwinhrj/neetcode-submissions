class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # dfs 
        count, v = 0, set()
        def dfs(p):
            v.add(p)
            directions = [[1,0], [-1,0], [0,1], [0,-1]]
            for d in directions:
                r, c = p[0] + d[0], p[1] + d[1]
                if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
                    if grid[r][c] == "1" and (r, c) not in v:
                        dfs((r, c))

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r, c) not in v:
                    dfs((r, c))
                    count += 1
        
        return count
