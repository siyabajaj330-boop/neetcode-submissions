# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        queue = []
        visited = set()
        if root:
            queue.append((root, 1))
        maxPath = 0
        while len(queue) > 0:
            print(queue)
            node, pathLen = queue.pop(0)
            if node in visited:
                continue
            visited.add(node)
            maxPath = max(maxPath, pathLen)
            if node.left:
                queue.append((node.left, pathLen + 1))
            if node.right:
                queue.append((node.right, pathLen + 1))

        return maxPath