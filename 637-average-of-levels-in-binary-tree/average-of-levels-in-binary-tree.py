class Solution:
    def averageOfLevels(self, root):
        from collections import deque
        q=deque([root])
        res=[]
        while q:
            total=0
            n=len(q)
            for _ in range(n):
                node=q.popleft()
                total+=node.val
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(total/n)
        return res
