
class Node:
    def __init__(self, data):   # data -> value stored in node
        self.data = data
        self.next = None

class Solution:
    def addOne(self,head):
        prev=None
        curr=head
        while curr is not None:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
            
        carry=1
        node=prev
        last=None
        while node and carry:
            total=node.data+carry
            node.data=total%10
            carry=total//10
            last=node
            node=node.next
        if carry:
            last.next=Node(carry)
         
        head=prev
        prev=None
        curr=head
        while curr is not None:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        return prev
            
            
            
            
            
            
            
            
            
            
            