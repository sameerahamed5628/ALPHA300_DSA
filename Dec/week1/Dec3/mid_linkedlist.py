# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):
        curr=head
        count=0
        while curr is not None:
            count+=1
            curr=curr.next
        n=count//2
        new=head
        for _ in range(n):
            new=new.next
        return new
        