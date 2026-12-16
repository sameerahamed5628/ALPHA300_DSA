class Node:
    def __init__(self):
        self.data = None
        self.next = None


class Solution:
    def splitList(self, head: 'Node') -> list['Node']:
        cur=head
        count=1
        while cur.next is not head:
            count+=1
            cur=cur.next
        tail=cur
        
        if count%2==0:
            cur=head
            for _ in range(count//2-1):
                cur=cur.next
            new=cur.next
            cur.next=head
            tail.next=new
        else:
            cur=head
            for _ in range((count+1)//2-1):
                cur=cur.next
            new=cur.next
            cur.next=head
            tail.next=new
        return [head,new]
                