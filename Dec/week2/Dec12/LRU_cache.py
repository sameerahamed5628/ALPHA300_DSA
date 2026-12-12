class Node:
    def __init__(self,key,value):
        self.key=key
        self.value=value
        self.next=None
        self.prev=None
class LRUCache(object):

    def __init__(self, capacity):
        self.capacity=capacity
        self.cache={}
        self.head=Node(0,0)
        self.tail=Node(0,0)
        self.head.next=self.tail
        self.tail.prev=self.head
    def get(self, key):
        if key not in self.cache:
            return -1
        node=self.cache[key]
        node.prev.next=node.next
        node.next.prev=node.prev

        node.next=self.head.next
        node.prev=self.head
        self.head.next.prev=node
        self.head.next=node

        return node.value
        

    def put(self, key, value):
        if key in self.cache:
            node=self.cache[key]
            node.value=value

            node.prev.next=node.next
            node.next.prev=node.prev

            node.next=self.head.next
            node.prev=self.head
            self.head.next.prev=node
            self.head.next=node
            return
        if len(self.cache)==self.capacity:
            least=self.tail.prev
            least.prev.next=least.next
            least.next.prev=least.prev
            del self.cache[least.key]
        new=Node(key,value)
        self.cache[key]=new
        new.next=self.head.next
        new.prev=self.head
        self.head.next.prev=new
        self.head.next=new
        
