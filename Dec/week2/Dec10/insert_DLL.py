class Node(object):
    def __init__ (self,val):
        self.val=val
        self.prev=None
        self.next=None
class MyLinkedList(object):

    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0

    def addAtIndex(self, index, val):
        if index<0 or index>self.size:
           return 
        new=Node(val)
        if self.size==0:
           self.head=new
           self.tail=new
        elif index==0:
           new.next=self.head
           self.head.prev=new
           self.head=new
        elif index==self.size:
            new.prev=self.tail
            self.tail.next=new
            self.tail=new
        else:
            if index<self.size//2:
                curr=self.head
                for _ in range(index):
                    curr=curr.next
            else:
                curr=self.tail
                for _ in range(self.size-1-index):
                    curr=curr.prev
            before=curr.prev
            new.prev=before
            before.next=new
            new.next=curr
            curr.prev=new
        self.size+=1