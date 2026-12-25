# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        def check_next_layer(node: TreeNode, depth: int):
            if node == None: 
                return 0
            depth += 1
            depths = []
            depths.append(depth)
            if node.left != None: 
                new_depth = check_next_layer(node.left, depth)
                depths.append(new_depth)
                print("left:",depths)
            if node.right != None: 
                depth = check_next_layer(node.right, depth)
                depths.append(depth)
                print("right:",depths)
            return max(depths)
        
        root_depth = 0
        return check_next_layer(root, root_depth)

