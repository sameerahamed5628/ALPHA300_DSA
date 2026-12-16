class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class Solution:
    def deleteNode(self, head, key):
        cur=head
        count=1
        while cur.next is not head:
            count+=1
            cur=cur.next
        tail=cur
        
        if tail is head and head.data==key:
            return None
            
        dummy=Node(0)
        dummy.next=head
        cur=dummy
        for _ in range(count):
            if cur.next.data==key:
                if cur is dummy:
                    if cur.next is tail:
                        return None
                    tail.next=cur.next.next
                cur.next=cur.next.next
                break
            else:
                cur=cur.next
        return dummy.next