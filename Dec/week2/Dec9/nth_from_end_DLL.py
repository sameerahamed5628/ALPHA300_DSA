class ListNode(object):
     def __init__(self, val=0, next=None,prev=None):
         self.val = val
         self.next = next
         self.prev= prev
class Solution(object):
    def removeNthFromEnd(self, head, n):
        count=0
        curr=head
        while curr is not None:
            count+=1
            curr=curr.next
        if n<=0 or n>count:
            return head
        curr=head
        for _ in range(count-n):
            curr=curr.next
        if curr.prev is not None:
            curr.prev.next=curr.next
        else:
            head=curr.next
        if curr.next is not None:
            curr.next.prev=curr.prev
        return head