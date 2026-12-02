class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        dummy=ListNode(0,head)
        front=dummy
        for _ in range(left-1):
            front=front.next
        start=front.next
        prev=None
        curr=start
        for _ in range(right-left+1):
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        front.next=prev
        start.next=curr
        return dummy.next
        