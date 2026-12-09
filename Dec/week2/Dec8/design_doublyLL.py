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
        

    def get(self, index):
        if index<0 or index>=self.size:
            return -1
        if index<self.size//2:
            curr=self.head
            for _ in range(index):
                curr=curr.next
        else:
            curr=self.tail
            for _ in range(self.size-1-index):
                curr=curr.prev
        return curr.val
        

    def addAtHead(self, val):
        new=Node(val)
        if self.head is None:
            self.head=self.tail=new
        else:
            new.next=self.head
            self.head.prev=new
            self.head=new
        self.size+=1

    def addAtTail(self, val):
        new=Node(val)
        if self.tail is None:
            self.head=self.tail=new
        else:
            new.prev=self.tail
            self.tail.next=new
            self.tail=new
        self.size+=1
        

    def addAtIndex(self, index, val):
        if index<0 or index>self.size:
            return
        if index==0:
            self.addAtHead(val)
            return
        if index==self.size:
            self.addAtTail(val)
            return
        if index<self.size//2:
            curr=self.head
            for _ in range(index):
                curr=curr.next
        else:
            curr=self.tail
            for _ in range(self.size-1-index):
                curr=curr.prev
        new=Node(val)
        before=curr.prev
        new.prev=before
        before.next=new
        new.next=curr
        curr.prev=new
        self.size+=1
        

    def deleteAtIndex(self, index):
        if index<0 or index>=self.size:
            return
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
        if before:
            before.next=after
        else:
            self.head=after
        if after:
            after.prev=before
        else:
            self.tail=before
        self.size-=1
        


