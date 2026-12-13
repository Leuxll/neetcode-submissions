class Node:
    def __init__(self, val: int):
        self.val = val
        self.next = None

class LinkedList:
    
    def __init__(self):
        self.dummy = Node(-1)
        self.tail = self.dummy
    
    def get(self, index: int) -> int:
        curr = self.dummy.next
        for _ in range(index):
            if not curr: return -1
            curr = curr.next
        return curr.val if curr else -1

    def insertHead(self, val: int) -> None:
        node = Node(val)
        node.next = self.dummy.next
        self.dummy.next = node
        if self.dummy is self.tail: 
            self.tail = node

    def insertTail(self, val: int) -> None:
        node = Node(val)
        self.tail.next = node
        self.tail = node

    def remove(self, index: int) -> bool:
        prev = self.dummy
        for _ in range(index):
            if not prev.next: return False
            prev = prev.next
        if not prev.next: return False
        if prev.next is self.tail:
            self.tail = prev
        prev.next = prev.next.next
        return True

    def getValues(self) -> List[int]:
        res = []
        curr = self.dummy.next
        while curr:
            res.append(curr.val)
            curr = curr.next
        return res