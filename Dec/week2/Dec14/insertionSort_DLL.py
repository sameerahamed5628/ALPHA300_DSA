class ListNode(object):
     def __init__(self, val=0, next=None,prev=None):
         self.val = val
         self.next = next
         self.prev=prev
class Solution(object):
    def insertionSortList(self, head):
        dummy=ListNode(0)
        cur=head
        while cur:
            nxt=cur.next
            prev=dummy
            while prev.next and prev.next.val<cur.val:
                prev=prev.next
            after=prev.next
            cur.next=after
            cur.prev=prev
            prev.next=cur
            if after:
                after.prev=cur
            cur=nxt
        head=dummy.next
        if head:
            head.prev=None
        return head