from os import *
from sys import *
from collections import *
from math import *

# Definition of Doubly Linked List
# class DLLNode:
#     def __init__(self, data=0, prev=None, next=None):
#         self.data = data
#         self.prev = prev
#         self.next = next

def countTriplets(head, x):
    size=0
    curr=head
    while curr is not None:
        size+=1
        curr=curr.next
    count=0
    tail=head
    while tail.next is not None:
        tail=tail.next
    start=head
    left=head.next
    right=tail
    for _ in range(size-2):
        while left!=right and left.prev!=right:
            add=start.data+left.data+right.data
            if add==x:
                count+=1
                left=left.next
                right=right.prev
            elif add<x:
                left=left.next
            else:
                right=right.prev
        start=start.next
        left=start.next
        right=tail
    return count