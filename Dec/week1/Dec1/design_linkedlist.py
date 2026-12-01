class Node(object):
    def __init__(self,val=0,next=None):
        self.val=val
        self.next=next
class MyLinkedList(object):

    def __init__(self):
        self.dummy=Node(0)
        self.size=0

    def get(self, index):
        if index<0 or index>=self.size:
            return -1
        curr=self.dummy
        for _ in range(index+1):
            curr=curr.next
        return curr.val
        

    def addAtHead(self, val):
        new=Node(val)
        new.next=self.dummy.next
        self.dummy.next=new
        self.size+=1

    def addAtTail(self, val):
        curr=self.dummy
        while curr.next is not None:
            curr=curr.next
        curr.next=Node(val)
        self.size+=1
    def addAtIndex(self, index, val):
        if index<0 or index>self.size:
            return
        prev=self.dummy
        for _ in range(index):
            prev=prev.next
        new=Node(val)
        new.next=prev.next
        prev.next=new
        self.size+=1
        
    def deleteAtIndex(self, index):
        if index<0 or index>=self.size:
            return
        curr=self.dummy
        for _ in range(index):
            curr=curr.next
        curr.next=curr.next.next
        self.size-=1
        