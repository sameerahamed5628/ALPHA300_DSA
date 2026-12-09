class ListNode(object):
     def __init__(self, val=0, next=None,prev=None):
         self.val = val
         self.next = next
         self.prev=prev
class Solution(object):
    def reverseList(self, head):
        curr=head
        prev=None
        while curr is not None:
            nxt=curr.next
            curr.prev=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        return prev

