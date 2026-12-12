class Node:
    def __init__(self,val):
        self.val=val
        self.next=None
        self.prev=None
class DLL:
    def __init__(self):
        self.head=None
        self.tail=None
    def movefront(self,node):
        if node is self.head:
            return
        node.prev.next=node.next
        if node is self.tail:
            self.tail=node.prev
        else:
            node.next.prev=node.prev
        node.next=self.head
        node.prev=self.head.prev
        self.head.prev=node
        self.head=node
