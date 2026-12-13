class ListNode(object):
    def __init__(self,val=0,next=None,prev=None):
        self.val=val
        self.next=next
        self.prev=prev
class Solution(object):
    def reverseKGroup(self, head, k):
        size=0
        cur=head
        while cur is not None:
            size+=1
            cur=cur.next
        dummy=ListNode(0,head)
        if head is not None:
            head.prev=dummy
        group=dummy
        while size>=k:
            cur=group.next
            for _ in range(k-1):
                new=cur.next
                cur.next=new.next
                if new.next is not None:
                    new.next.prev=cur
                new.next=group.next
                group.next.prev=new
                group.next=new
                new.prev=group
            group=cur
            size-=k
        if dummy.next is not None:
            dummy.next.prev=None
        return dummy.next

        