
class Solution:
    def widthOfBinaryTree(self, root):
        from collections import deque
        q=deque([(root,0)])
        ans=0

        while q:
            size=len(q)
            start=q[0][1]
            end=0

            for _ in range(size):
                node,idx=q.popleft()
                idx-=start
                end=idx

                if node.left:
                    q.append((node.left,2*idx))
                if node.right:
                    q.append((node.right,2*idx+1))

            ans=max(ans,end+1)

        return ans
