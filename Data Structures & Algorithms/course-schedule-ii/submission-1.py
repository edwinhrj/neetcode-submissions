class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # topo sort
        # use adjacency matrix to find in degree array +=1
        # DAG, find in degree array, then enqueue those w indegree = 0
        # while q, decrement indegree
        # once indegree = 0, append to queue 

        # create adj matrix
        from collections import defaultdict, deque

        d, in_deg, q, topo = defaultdict(list), [0] * numCourses, deque(), []
        for n in prerequisites:
            d[n[1]].append(n[0])
        
        for k, v in d.items():
            for value in v:
                in_deg[value] += 1
        
        for i in range(numCourses):
            if in_deg[i] == 0:
                q.append(i)
        
        while q:
            curr = q.popleft()
            topo.append(curr)

            for v in d[curr]:
                in_deg[v] -= 1
                if in_deg[v] == 0:
                    q.append(v)
            
        return topo if len(topo) == numCourses else []


        
        


