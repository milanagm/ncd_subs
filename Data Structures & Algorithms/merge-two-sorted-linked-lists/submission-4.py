# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 == None: 
            return list2
        elif list2 == None: 
            return list1
        
        current = None
        free1 = list1 
        free2 = list2 

        if free1.val <= free2.val: 
            current, head = free1, free1
            free1 = current.next
        else: #free1 > free2
            current, head = free2, free2
            free2 = current.next

        while free1 != None and free2 != None: 
            if free1.val <= free2.val: 
                current.next = free1
                current = free1
                free1 = current.next
            else: #free1 > free2
                current.next = free2
                current = free2
                free2 = current.next
        
        if free1 == None: 
            current.next = free2
            current = free2
            free2 = current.next

        elif free2 == None:  
            current.next = free1
            current = free1
            free1 = current.next
        
        return head
        
        
    