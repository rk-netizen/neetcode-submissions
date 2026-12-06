# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head or head.next is None: return False

        temp=set()
        node=head

        while node and node.next:
            if node in temp: return True
            temp.add(node)
            node=node.next
        return False

        