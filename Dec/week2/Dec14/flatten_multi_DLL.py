"""
# Definition for a Node.
class Node(object):
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution(object):
    def flatten(self, head):
        cur=head
        while cur:
            if cur.child:
                tail=cur.child
                while tail.next:
                    tail=tail.next
                
                tail.next=cur.next
                if cur.next:
                    cur.next.prev=tail

                cur.next=cur.child
                cur.child.prev=cur
                cur.child=None
            cur=cur.next
        return head