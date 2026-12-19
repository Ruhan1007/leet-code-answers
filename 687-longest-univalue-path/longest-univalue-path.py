class Solution:
    def longestUnivaluePath(self, root: Optional[TreeNode]) -> int:
        ans = 0
        def dfs(node):
            nonlocal ans
            if not node:
                return 0
            l = dfs(node.left)
            r = dfs(node.right)
            left = l + 1 if node.left and node.left.val == node.val else 0
            right = r + 1 if node.right and node.right.val == node.val else 0
            ans = max(ans, left + right)
            return max(left, right)
        dfs(root)
        return ans