class Node:
    def __init__(self,val):
        self.data = val
        self.left = None
        self.right = None

class Solution:
    def bTreeToCList(self, root) -> 'Node':
        if root is None:
            return None
        
        stack=[]
        cur=root
        first=None
        prev=None
        
        while cur is not None or stack:
            while cur is not None:
                stack.append(cur)
                cur=cur.left
            cur=stack.pop()
            
            if prev is None:
                first=cur
            else:
                prev.right=cur
                cur.left=prev
            prev=cur
            cur=cur.right
            
        prev.right=first
        first.left=prev
        return first