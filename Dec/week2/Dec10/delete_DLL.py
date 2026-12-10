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

    def deleteAtIndex(self, index):
        if index<0 or index>=self.size:
           return 
        if self.size==1:
            self.head=None
            self.tail=None
        elif index==0:
            self.head=self.head.next
            self.head.prev=None
        elif index==self.size-1:
            self.tail=self.tail.prev
            self.tail.next=None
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
            after=curr.next
            before.next=after
            after.prev=before
        self.size-=1

