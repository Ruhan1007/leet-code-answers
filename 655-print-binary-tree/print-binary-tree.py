
class Solution:
    def printTree(self, root):
        def height(node):
            if not node:
                return 0
            return 1+max(height(node.left),height(node.right))

        h=height(root)
        m=h
        n=2**h-1
        res=[[""]*n for _ in range(m)]

        def dfs(node,r,c):
            if not node:
                return
            res[r][c]=str(node.val)
            offset=2**(h-r-2)
            if node.left:
                dfs(node.left,r+1,c-offset)
            if node.right:
                dfs(node.right,r+1,c+offset)

        dfs(root,0,(n-1)//2)
        return res
