# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # as long as q <= currNode is <= p or vice versa -> LCA
        # if currNode is > p and q, currNode need shift left
        # if currNode is < p and q, currNode need shift right
        while root:
            if q.val <= root.val <= p.val or p.val <= root.val <= q.val:
                return root
            if root.val > p.val and root.val > q.val:
                root = root.left
            if root.val < p.val and root.val < q.val:
                root = root.right
        
        return root