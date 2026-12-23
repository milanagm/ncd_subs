# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        nodes = []
        current = head
        l = 0
        while current.next != None:
            nodes.append(current)
            l += 1
            current = current.next
        nodes.append(current)
        l += 1

        rem = l - n 
        if nodes[rem] == nodes[0]:  # 4 -1 (anfang weg) 
            if l == 1: 
                return None
            else:
                return nodes[1]
        elif nodes[rem] == nodes[-1]: # 4 - 1 (ende weg)
            nodes[rem-1].next = None
            return nodes[0]
        else: 
            nodes[rem-1].next = nodes[rem+1]
            return nodes[0]