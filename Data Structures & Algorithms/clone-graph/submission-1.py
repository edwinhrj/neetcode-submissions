"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # for deep copy questions, always use oldToNew hashmap to store!
        # graph to recurse from node to node need dfs its nei

        oldToNew = {}
        def dfs(node):
            # base case
            if node in oldToNew:
                return oldToNew[node] # return copy node (called when prev stack copy wants to append this curr node's copy to its neighbor list)

            copy = Node(node.val)
            oldToNew[node] = copy

            for nei in node.neighbors:
                # create the neighbor copy as well, using recursive dfs
                nei_copy = dfs(nei)
                copy.neighbors.append(nei_copy)

            return copy
        if not node:
            return None
        dfs(node)
        return oldToNew[node]
