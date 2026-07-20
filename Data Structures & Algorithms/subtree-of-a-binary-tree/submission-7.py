# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # do a dfs for every single node
        # for each node, if node.val == subRoot.val do a comparison dfs on 
        # both and if any node is not equal, return False, else True
        is_sub = False
        def traverse(node):
            nonlocal is_sub
            if not node or is_sub:
                return
            if node.val == subRoot.val:
                is_sub = dfs_comp(node, subRoot)
            traverse(node.left)
            traverse(node.right)
            
        def dfs_comp(n1, n2):
            # base case when one is empty, one is not
            if (not n1 and n2) or (not n2 and n1):
                return False
            if not n1 and not n2:
                return True
            # base case when value not equal
            if n1.val != n2.val:
                return False
            return dfs_comp(n1.left, n2.left) and dfs_comp(n1.right, n2.right)
        traverse(root)
        return is_sub

