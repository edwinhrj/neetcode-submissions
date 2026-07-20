# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # search bst for node, if node.left or node.right dont have, just insert lor
        res = root
        if not root:
            return TreeNode(val)
        while root:
            # if smaller
            if val < root.val:
                # if nothing is there, just insert
                if not root.left:
                    root.left = TreeNode(val)
                    break
                else:
                    root = root.left # cont. traversing
            
            # if >=
            else:
                if not root.right:
                    root.right = TreeNode(val)
                    break
                else:
                    root = root.right
        return res