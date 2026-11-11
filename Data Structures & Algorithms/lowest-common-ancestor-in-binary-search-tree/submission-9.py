# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        while root.val > max(q.val, p.val) or root.val < min(q.val, p.val):

            if root.val > max(q.val, p.val):
                root = root.left
            if root.val < min(q.val, p.val):
                root = root.right

        return root