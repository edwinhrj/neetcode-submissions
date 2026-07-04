class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # edgelist -> kahns algo for toposort
        from collections import deque, defaultdict

        in_degree, adj, topo, q = [0] * numCourses, defaultdict(list), [], deque()
        for u, v in prerequisites:
            in_degree[u] += 1
            adj[v].append(u)
        
        for i, n in enumerate(in_degree):
            if n == 0:
                q.append(i)
        
        while q:
            curr = q.popleft()
            topo.append(curr)
            for n in adj[curr]:
                in_degree[n] -= 1
                if in_degree[n] == 0:
                    q.append(n)
        
        return True if len(topo) == numCourses else False
