class Node:
    def __init__(self, val=None, next=None):
        self.val = val
        self.next = next


def insert(head, insertVal):
    new=Node(insertVal)
    if head is None:
        new.next=new
        return new

    prev=head
    curr=head.next
    while True:
        if prev.val<=insertVal<=curr.val:
            break
        if prev.val>curr.val and (insertVal>=prev.val or insertVal<=curr.val):
            break
        prev=curr
        curr=curr.next

        if prev is head:
            break
    prev.next=new
    new.next=curr
    return head