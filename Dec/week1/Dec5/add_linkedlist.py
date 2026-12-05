class ListNode(object):
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        dummy=ListNode(0)
        add=dummy
        carry=0
        while l1 or l2 or carry:
            x=l1.val if l1 else 0
            y=l2.val if l2 else 0
            summ=x+y+carry

            add.next=ListNode(summ%10)
            carry=summ//10
            if l1:
                l1=l1.next
            if l2:
                l2=l2.next
            add=add.next
        return dummy.next        