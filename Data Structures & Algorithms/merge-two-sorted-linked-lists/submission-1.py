# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        values = []
        curr = list1
        while curr is not None:
            values.append(curr.val)
            curr = curr.next
        curr = list2
        while curr is not None:
            values.append(curr.val)
            curr = curr.next
        values.sort()

        if len(values) == 0:
            return list1
            
        res = ListNode(values[0])
        prev = res
        for valIndex in range (1, len(values)):
            curr = ListNode(values[valIndex])
            prev.next = curr
            prev = curr
        return res




        