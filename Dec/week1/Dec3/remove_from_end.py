
class ListNode(object):
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        curr=head
        count=0
        while curr is not None:
            count+=1
            curr=curr.next
        m=count-n

        dummy=ListNode(0,head)
        curr=dummy
        for _ in range(m):
            curr=curr.next
        curr.next=curr.next.next
        return dummy.next