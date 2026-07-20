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
            left_branch, right_branch = True, True
            
            # global check within min, max bounds
            if minimum < node.val < maximum:
                if node.left:
                    # local check
                    if node.left.val < node.val:
                        left_branch = dfs(node.left, minimum, node.val)
                    else:
                        left_branch = False

                if node.right:
                    # local check
                    if node.right.val > node.val:
                        right_branch = dfs(node.right, node.val, maximum)
                    else:
                        right_branch = False

                return right_branch and left_branch
            return False
        
        return dfs(root, -math.inf, math.inf)
                
                


            