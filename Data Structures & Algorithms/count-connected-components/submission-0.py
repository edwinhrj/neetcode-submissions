class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # dfs
        # while len(visited) != n, keep dfs on nodes not in visited
        # after every successful dfs, count += 1

        from collections import defaultdict
        adj, count, visited, nodes = defaultdict(list), 0, set(), []
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        for i in range(n):
            nodes.append(i)
        
        def dfs(node, visited):
            visited.add(node)
            for nei in adj[node]:
                if nei not in visited:
                    dfs(nei, visited)

        while len(visited) != n:
            # call dfs on the nodes not in visited
            node = nodes.pop()
            if node not in visited:
                dfs(node, visited)
                count += 1
        
        return count