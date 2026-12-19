# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        seen_p = []
        seen_q = set()

        # p finden 
        current = root
        seen_p.append(current)
        while current.val != p.val:
            if current.val <= p.val:
                current = current.right
                seen_p.append(current)
            else: 
                current = current.left
                seen_p.append(current)
        # q finden
        current = root
        seen_q.add(current.val)
        while current.val != q.val:
            if current.val <= q.val:
                current = current.right
                seen_q.add(current.val)
            else: 
                current = current.left
                seen_q.add(current.val)
        
        for i in reversed(seen_p): 
            print(i.val)
            if i.val in seen_q:
                return i

