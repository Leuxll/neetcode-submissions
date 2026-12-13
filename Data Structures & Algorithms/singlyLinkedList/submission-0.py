class Node:
    def __init__(self, val: int):
        self.val = val
        self.next = None

    # def __str__(self):
    #     return self.val + str(self.next)

class LinkedList:
    
    def __init__(self):
        self.head = None
    
    def get(self, index: int) -> int:
        if self.head == None: return -1
        curr = self.head
        i = index
        while curr and i > 0:
            curr = curr.next
            i -= 1
        return curr.val if curr else -1

    def insertHead(self, val: int) -> None:
        newNode = Node(val)
        newNode.next = self.head
        self.head = newNode

    def insertTail(self, val: int) -> None:
        if not self.head:
            self.insertHead(val)
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = Node(val)
        print(self.getValues())

    def remove(self, index: int) -> bool:
        prev = None
        curr = self.head
        i = index
        while i > 0:
            if curr == None:
                return False
            prev = curr
            curr = curr.next
            i -= 1
        if not curr:
            return False
        elif not prev:
            self.head = curr.next
        else:
            prev.next = curr.next
        return True

    def getValues(self) -> List[int]:
        res = []
        curr = self.head
        while curr:
            res.append(curr.val)
            curr = curr.next
        return res