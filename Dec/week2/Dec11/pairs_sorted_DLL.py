class Node:
    def __init__(self, data=0, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev


# Don't change the code above.


def findPairs(head: Node, k: int):
    out=[]
    tail=head
    while tail.next is not None:
        tail=tail.next
    left=head
    right=tail
    while left!=right and left.prev!=right:
        add=left.data+right.data
        if add==k:
            out.append([left.data,right.data])
            left=left.next
            right=right.prev
        elif add<k:
            left=left.next
        else:
            right=right.prev
    return out
