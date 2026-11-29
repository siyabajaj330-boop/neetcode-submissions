# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        nodeMap = dict()
        curr = head
        index = 0
        numNodes = 0

        while curr is not None:
            nodeMap[index] = curr
            index += 1
            numNodes += 1
            curr = curr.next 

        if numNodes == 0 or numNodes == 1: # trivial case
            return 

        l = 0
        r = len(nodeMap) - 1
        head = nodeMap[l]

        while l < r:
            first = nodeMap[l]
            second = nodeMap[r]
            first.next = second
            second.next = nodeMap[l + 1]
            l += 1
            r -= 1

        nodeMap[l].next = None
