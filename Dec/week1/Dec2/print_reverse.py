class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def print_reverse(curr):
  if curr is None:
    return
  print_reverse(curr.next)
  print(curr.data)
  
head=Node(1)
head.next=Node(2)
head.next.next=Node(3)
print_reverse(head)