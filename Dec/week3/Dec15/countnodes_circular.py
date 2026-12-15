class Node:
    def __init__(self, val, next=None,prev=None):
        self.val = val
        self.next = next
        self.prev=prev

class CircularLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

def count_nodes(head):
    if head is None:
        return 0
    count=1
    cur=head.next
    while cur is not head:
        count+=1
        cur=cur.next
    return count