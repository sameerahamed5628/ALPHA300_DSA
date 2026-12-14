class ListNode(object):
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class Solution(object):
    def sortList(self, head):
        if not head or not head.next:
            return head
        slow=head
        fast=head.next
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        right=slow.next
        slow.next=None
        right.prev=None

        a=self.sortList(head)
        b=self.sortList(right)

        dummy=ListNode(0)
        tail=dummy
        while a and b:
            if a.val<=b.val:
                tail.next=a 
                a.prev=tail
                a=a.next
            else:
                tail.next=b
                b.prev=tail
                b=b.next
            tail=tail.next
        last=a or b
        tail.next=last
        if last:
            last.prev=tail
        out=dummy.next
        out.prev=None
        return out