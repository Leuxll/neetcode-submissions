# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = res = ListNode()
        curr1, curr2 = list1, list2
        while curr1 and curr2:
            val1 = curr1.val
            val2 = curr2.val
            if val1 <= val2:
                newNode = ListNode(val1)
                res.next = newNode
                curr1 = curr1.next
            else:
                newNode = ListNode(val2)
                res.next = newNode
                curr2 = curr2.next
            res = res.next
        res.next = curr1 or curr2
        return dummy.next