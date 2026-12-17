class ListNode:
    def __init__(self,val=0,next=None):
        self.val=val
        self.next=next

def to_singly(head):
    if head is None:
        return None
    cur=head
    while cur.next is not head:
        cur=cur.next
    cur.next=None
    return head