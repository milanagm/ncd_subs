# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        def get_branch_parents(node: TreeNode): 
            if node == None: 
                return 

            parents = []
            parents.append(node)
            if node.left != None:
                parents.extend(get_branch_parents(node.left))
            if node.right != None:
                parents.extend(get_branch_parents(node.right))

            return parents
        
        def switch_kids(node:TreeNode):
            left = node.left
            right = node.right
            node.left = right
            node.right = left
            return node

        parents = get_branch_parents(root)
        if root != None:
            for i in range(len(parents)-1 , -1, -1): 
                switch_kids(parents[i])
        
        return root