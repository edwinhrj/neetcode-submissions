# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # top down approach
        # carry down the max and min to the child, recurse from there,
        # if at each node, left is within the max, continue if right is
        
        def dfs(node, minimum, maximum):
            if not node:
                return True
            
            if minimum < node.val < maximum:
                return dfs(node.left, minimum, node.val) and dfs(node.right, node.val, maximum)
            else:
                return False
        return dfs(root, -math.inf, math.inf)

