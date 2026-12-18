class newNode:
    def __init__(self, val):
        self.val = val
        self.next = None

def getLastTwoPerson(n):
    total = n
    head=newNode(1)
    prev=head
    for i in range(2,n+1):
        prev.next=newNode(i)
        prev=prev.next
    prev.next=head

    prev=head
    while total!=2:
        prev.next.next=prev.next.next.next
        prev=prev.next
        total-=1
    return(prev.val,prev.next.val)