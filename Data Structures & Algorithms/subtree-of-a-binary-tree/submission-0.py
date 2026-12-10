# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:  

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        if (p is not None and q is not None) and (p.val != q.val):
            return False
        
        if (p is not None and q is None) or (q is not None and p is None):
            return False

        if (p is not None) and (q is not None):
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

        return True 


    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        currLeft = root
        currRight = root

        found = False 
        
        while (currLeft) and (not found):
            if currLeft.val == subRoot.val:
                found = self.isSameTree(currLeft, subRoot)
            currLeft = currLeft.left

        while (currRight) and (not found):
            if currRight.val == subRoot.val:
                found = self.isSameTree(currRight, subRoot)
            currRight = currRight.right
            
        
        return found 




        