class Node:
    def __init__(self, x):
        self.data = x
        self.next = None
        self.prev = None

class Solution:
    def insertInTail(self, head, data):
        new=Node(data)
        if head is None:
            return new
        curr=head
        while curr.next is not None:
            curr=curr.next
        curr.next=new
        if curr:
            new.prev=curr
        return head