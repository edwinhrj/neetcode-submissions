class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # DAG, topo sort; bfs
        # adjacency matrix
        # 0: [0, 1,2]
        # 1: [1, 3]

        # form indegree array on len(num)*[0]

        # for each list of nodes in val of adj, += 1 to indegree index

        # put index of 0 indeg to queue and topo_sort array
        # look up adj, and -= the index to 0
        # any 0 put inside queue and put to topo_sort array

        # outside loop, check if numcourses == len(topo); else no topo

        from collections import deque, defaultdict
        q = deque()

        adj_mat, indeg, topo = defaultdict(list), [0]*numCourses, []
        for n in prerequisites:
            adj_mat[n[1]].append(n[0])
        for _, v in adj_mat.items():
            for n in v:
                indeg[n] += 1
        for i in range(numCourses):
            if indeg[i] == 0:
                q.append(i)
                topo.append(i)
        
        while q:
            curr = q.popleft()
            for v in adj_mat[curr]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
                    topo.append(v)
        
        if numCourses == len(topo):
            return True
        else:
            return False
                

        
        