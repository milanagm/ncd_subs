# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        diff = 0

        def depth(node: TreeNode):
            nonlocal diff 
            if node == None: 
                return 0
            
            diff = max(diff, abs(depth(node.left) - depth(node.right)))
        
            return 1 + max(depth(node.left), depth(node.right))
        
        return depth(root) <= 1