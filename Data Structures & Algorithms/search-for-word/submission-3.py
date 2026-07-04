class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # iterate thru board, only start backtrack when elem == word[0]

        # for elem, run backtrack dfs with increasing i = len(word) counter -> need take note 
        # of boundaries
        def dfs(point, visited, i, solution):
            r, c = point[0], point[1]

            if i < len(word) and board[r][c] == word[i]:
                solution += board[r][c]
            else:
                return 

            if solution == word:
                return True

            visited.add(point)
            directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
            for d in directions:
                nr, nc = point[0] + d[0],  point[1] + d[1]
                new = (nr, nc)
                if 0 <= nr < len(board) and 0 <= nc < len(board[0]) and new not in visited: # visited check is here
                    if dfs(new, visited, i + 1, solution):
                        return True
            
            # for every failed dead end path, have to backtrack up to the most recent correct node
            visited.remove(point)

            return False
            
        for r in range(len(board)):
            for c in range(len(board[0])):
                # start backtrack
                if board[r][c] == word[0]:
                    if dfs((r, c), set(), 0, ""):
                        return True
        
        return False