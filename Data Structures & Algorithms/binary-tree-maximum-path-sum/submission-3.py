# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

import math

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        path_sum = -math.inf
        # bottom up approach,
        # only add + nodes to path_sum
        def dfs(node):
            nonlocal path_sum
            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)

            # take local path sum and upd global
            path_sum = max(path_sum, node.val + left + right)

            # for what to return:
            # return max(node + left, node + right, node, 0)
            
            return max(node.val + left, node.val + right, node.val, 0) 
        
        dfs(root)
        return path_sum
        
