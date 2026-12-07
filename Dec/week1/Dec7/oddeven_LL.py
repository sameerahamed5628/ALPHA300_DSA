class ListNode(object):
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution(object):
    def oddEvenList(self, head):
        if not head:
            return head
        dummy=ListNode(0,head)
        odd=dummy.next
        even=dummy.next.next
        new=even
        while even and even.next:
            odd.next=even.next
            odd=odd.next
            even.next=odd.next
            even=even.next
        odd.next=new
        return dummy.next