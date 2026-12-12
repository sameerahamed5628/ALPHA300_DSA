class Node():
    def __init__(self,val):
        self.val=val
        self.next=None
        self.prev=None
class DLL():
    def __init__(self):
        self.head=None
        self.tail=None
    def deletelast(self):
        if self.tail is None:
            return
        if self.tail==self.head:
            self.head=None
            self.tail=None
            return
        self.tail.prev.next=None
        self.tail=self.tail.prev