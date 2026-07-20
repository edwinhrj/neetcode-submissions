# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # dfs
        # for validating BST, always do a minimum/maximum carry over, since we have
        # to solve the constraints for local as well as globally

        def dfs(node, minimum, maximum):
            if not node:
                return True
            
            # global check within min, max bounds
            if minimum < node.val < maximum:
                return dfs(node.right, node.val, maximum) and dfs(node.left, minimum, node.val)
            
            return False
        
        return dfs(root, -math.inf, math.inf)
                
                


            