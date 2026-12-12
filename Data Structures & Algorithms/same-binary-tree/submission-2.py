# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        queuep = deque([p])
        queueq = deque([q])
        visitedp = []
        visitedq = []

        # run bfs on each tree
        # build the layer by layer order of each tree into two separate arrays
        # check if array1 == array2

        while queuep and queueq:
            vp = queuep.popleft()
            vq = queueq.popleft()

            if not vp and not vq: continue
            if not vp or not vq: return False
            if vp.val != vq.val: return False
            
            queuep.append(vp.left) 
            queuep.append(vp.right)

            queueq.append(vq.left)
            queueq.append(vq.right) 

            visitedp.append(vp.val)
            visitedq.append(vq.val)
        
        return visitedp == visitedq