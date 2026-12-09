class Node:
    def __init__(self, x):
        self.data = x
        self.next = None
        self.prev = None

class Solution:
    def insertInHead(self, head, data):
        new=Node(data)
        if head is None:
            return new
        new.next=head
        head.prev=new
        return new