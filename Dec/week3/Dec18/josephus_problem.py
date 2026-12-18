class Node(object):
    def __init__(self,val):
        self.val=val
        self.next=None

class Solution(object):
    def findTheWinner(self, n, k):
        head=Node(1)
        prev=head
        for i in range(2,n+1):
            node=Node(i)
            prev.next=node
            prev=node
        prev.next=head

        cur=head
        while cur.next !=cur:
            for _ in range(k-1):
                prev=cur
                cur=cur.next
            prev.next=cur.next
            cur=prev.next
        return cur.val