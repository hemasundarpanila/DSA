# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        slow=head
        fast=head
        while fast is not None and fast.next is not None:
            slow=slow.next
            fast=fast.next.next
        if fast:
            slow=slow.next
        prev=None
        temp=slow
        while temp is not None:
            new_node=temp.next
            temp.next=prev
            prev=temp
            temp=new_node
        first=head
        second=prev
        while second:
            if first.val!=second.val:
                return False
            first=first.next
            second=second.next
        return True
















        # a=[]
        # temp=head
        # while temp:
        #     a.append(temp.val)
        #     temp=temp.next
        # if a==a[::-1]:
        #     return True
        # else:
        #     return False
        