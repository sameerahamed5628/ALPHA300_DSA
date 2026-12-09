''' Structure of doubly linked list Node
  class Node:
      def __init__(self, x):
          self.data = x
          self.next = None
          self.prev = None
'''
class Solution:
    def displayList(self, head):
        out=[[],[]]
        curr=head
        tail=None
        while curr is not None:
            out[0].append(curr.data)
            tail=curr
            curr=curr.next
        back=tail
        while back is not None:
            out[1].append(back.data)
            back=back.prev
        return out
            