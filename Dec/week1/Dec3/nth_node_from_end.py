class ListNode(object):
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution(object):
    def NthFromEnd(self, head, n):
        curr=head
        count=0
        while curr is not None:
            count+=1
            curr=curr.next
        m=count-n
        if n>count:
            return -1
        dummy=ListNode(0,head)
        curr=dummy
        for _ in range(m+1):
            curr=curr.next
        
        return curr.val