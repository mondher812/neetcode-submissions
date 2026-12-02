# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = collections.deque()
        if not root:
            return []
        q.append(root)
        o = []
        while len(q)>0:
            i = len(q)
            l = []
            while i > 0:
                x =q.popleft()
                if x.left:
                    q.append(x.left)
                if x.right:
                    q.append(x.right)
                i-=1
                l.append(x.val)
            o.append(l)
        return o



