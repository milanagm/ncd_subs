# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_depth = 0

        def get_depth(node: TreeNode):
            nonlocal max_depth
            if node == None: 
                return 0
            
            left = get_depth(node.left)
            right = get_depth(node.right)

            max_depth = max(max_depth, left + right)

            return 1+ max(left, right)

        get_depth(root)
        return max_depth