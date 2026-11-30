# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        nodeMap = dict()
        index = 0
        curr = head
        numNodes = 0
        while curr is not None:
            nodeMap[index] = curr
            index += 1
            numNodes += 1
            curr = curr.next

        curr = head 
        if numNodes - n == 0:
            curr = head.next
            head = curr
            nodeMap[0].next = None
            
        i = 0
        while i < (numNodes - 1) and (curr is not None):

            if (i == numNodes - n - 1):
                curr.next = nodeMap[numNodes - n].next
                break
            
            curr = curr.next
            i += 1

        if nodeMap[numNodes - n].next is not None:
            nodeMap[numNodes - n].next = None

        return head if numNodes > 1 else None


        