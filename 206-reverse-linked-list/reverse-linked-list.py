# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        c=head
        b=None
        while c != None:
            a=c.next
            c.next=b
            b=c
            c=a
        return b
        