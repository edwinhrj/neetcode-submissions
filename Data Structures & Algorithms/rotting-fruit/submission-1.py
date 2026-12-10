class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # multi source bfs
        # all_banana set, rotten set, fresh set
        # put all rotten in queue
        # bfs with counter at each level
        # at the end, if len(rotten) = len(banana) return count else -1
        from collections import deque
        all_banana, rotten, fresh, q, count = set(), set(), set(), deque(), 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1 or grid[r][c] == 2:
                    all_banana.add((r, c))
                    if grid[r][c] == 1:
                        fresh.add((r, c))
                    else:
                        rotten.add((r, c))
                        q.append((r, c))
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        while q and len(rotten) < len(all_banana):
            for _ in range(len(q)):
                curr = q.popleft()
                for d in directions:
                    r, c = curr[0] + d[0], curr[1] + d[1]
                    if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and (r, c) not in rotten and (r, c) in all_banana:
                        rotten.add((r, c))
                        q.append((r, c))
            count += 1
            
        return count if len(all_banana) == len(rotten) else -1


        

