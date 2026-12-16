class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Solution:
    def isCircular(self, head):
        cur=head
        while cur:
            if cur.next==head:
                return True
            elif cur.next==None:
                return False
            cur=cur.next