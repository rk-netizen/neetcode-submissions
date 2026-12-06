# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # SC O(1)
        # TC O(n+m); n= no of nodes in list1 + m=no of nodes in list 2

        l1,l2=list1,list2
        dummy=ListNode()
        tail=dummy

        while l1 is not None and l2 is not None:
            if l1.val<l2.val:
                tail.next=l1
                l1=l1.next
                tail=tail.next
            else:
                tail.next=l2
                l2=l2.next
                tail=tail.next
        if l1 and not l2: tail.next=l1
        if l2 and not l1: tail.next=l2
        return dummy.next
        