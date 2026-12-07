# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        mid=head
        end=head
        while end and end.next:
            mid=mid.next
            end=end.next.next
        prev=None
        curr=mid
        while curr:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        left=head
        right=prev
        while right:
            if left.val != right.val:
                return False
            left=left.next
            right=right.next
        return True
        