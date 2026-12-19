# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        current = head
        seen = set()

        if head == None: 
            return False 
            
        while current.next != None: 
            if current.val in seen: 
                return True
            nxt = current.next
            seen.add(current.val)
            current = nxt
        
        return False

        