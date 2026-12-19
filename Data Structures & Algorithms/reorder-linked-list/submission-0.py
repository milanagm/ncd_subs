# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # [0, n-1, 1, n-2, 2, n-3, ...]
        array = []
        new = []
        
        while head != None: #liste in array übertragen
            array.append(head)
            head = head.next

        if array == [] or len(array) == 2: 
            return head
        else: 
            new.append(array[0])

        k = (len(array)) // 2 #anz paare aufgerundet
        n = len(array)
        for i in range(1, k+1, 1):
            new.append(array[n-i])
            new.append(array[i]) 

        i = 1
        current = new[0]
        print(current.val)
        while i < len(new): 
            current.next = new[i]
            current = new[i]
            print(current.val)
            i += 1
        current.next = None 

        return head
        



        