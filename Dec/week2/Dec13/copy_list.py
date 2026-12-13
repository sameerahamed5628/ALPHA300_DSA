
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution(object):
    def copyRandomList(self, head):
        if head is None:
            return None
        copy={}
        cur=head
        while cur is not None:
            copy[cur]=Node(cur.val)
            cur=cur.next
        cur=head
        while cur is not None:
            copy[cur].next=copy.get(cur.next)
            copy[cur].prev=copy.get(cur.prev)
            copy[cur].random=copy.get(cur.random)
            cur=cur.next
        return copy[head]