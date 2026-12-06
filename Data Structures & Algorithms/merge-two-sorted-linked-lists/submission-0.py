# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy=ListNode()
        temp=dummy
        l1,l2=list1,list2

        while l1 is not None and l2 is not None:
            if l1.val < l2.val:
                temp.next=l1
                l1=l1.next
            else:
                temp.next=l2
                l2=l2.next
            temp=temp.next
            
        if l1 is not None: temp.next=l1
        if l2 is not None: temp.next=l2
        return dummy.next
        
        