# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        size = 0
        cur = head
        while cur:
            size += 1
            cur = cur.next
        stopNode = size - n

        dummy = ListNode(next=head)
        cur = dummy
        while stopNode > 0:
            cur = cur.next
            stopNode -= 1
        cur.next = cur.next.next
        return dummy.next