class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # tree is undirected acyclic graph -> detect cycle using dfs with prev
        # in the checking of neighbors, if nei == prev, skip this node -> logic 
        # acts as a marker against gg back to the node 

        # form adj list first
        from collections import defaultdict
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        # check for cycle as well as all nodes are connected
        # cycle -> from dfs, if nei != prev and in visited -> means cycle
        # connected -> visited set = n
        visited = set()
        def dfs(node, prev, visited):
            # if new node being traversed is alr visited, there is a cycle
            if node in visited:
                return False
            
            visited.add(node)

            for n in adj[node]: # check for all nei
                if n == prev:
                    continue
                # call dfs on any node that is not the prev,
                # let outer if statement catch it
                if not dfs(n, node, visited):
                    return False
            # if go visite all nodes, and no repeat, then no cycle
            return True
        
        return True if dfs(0, -1, visited) and len(visited) == n else False

        