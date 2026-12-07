from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        sol=[]
        def bfs(root):
            nonlocal sol
            ifzie=True
            q=deque()
            q.append(root)
            ans=[]
            sol.append(root.val)
            ans.append(sol)
            while q:
                sol=[]
                for i in range(len(q)):
                    t=q.popleft()
                    if t.left:
                        sol.append(t.left.val)
                        q.append(t.left)
                    if t.right:
                        sol.append(t.right.val)
                        q.append(t.right)
                if ifzie:
                    print(34)
                    ans.append(sol[::-1])
                    ifzie=False
                else:
                    print((9))
                    ans.append(sol)
                    ifzie=True
            return ans[:len(sol)-1]
        if root is not None:
            cf=bfs(root)
            return cf
        else:
            return []
                    