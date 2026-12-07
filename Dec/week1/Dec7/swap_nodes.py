
class ListNode(object):
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution(object):
    def swapPairs(self, head):
        dummy=ListNode(0,head)
        prev=dummy
        while prev.next and prev.next.next:
            one=prev.next
            two=one.next
            one.next=two.next
            two.next=one
            prev.next=two
            prev=one
        return dummy.next
