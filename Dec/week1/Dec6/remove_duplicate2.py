class ListNode(object):
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        curr=head
        doop=[]
        while curr is not None and curr.next is not None:
            if curr.val==curr.next.val:
                doop.append(curr.val)
                curr.next=curr.next.next
            else:
                curr=curr.next
        dummy=ListNode(0,head)
        curr=dummy
        while curr.next is not None:
            if curr.next.val in doop:
                curr.next=curr.next.next
            else:
                curr=curr.next
        return dummy.next
        