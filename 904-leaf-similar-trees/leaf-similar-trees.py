class Solution:
    def leafSimilar(self, root1, root2) -> bool:
        def leaves(node):
            result = []
            stack = [node]
            while stack:
                cur = stack.pop()
                if not cur:
                    continue
                if not cur.left and not cur.right:
                    result.append(cur.val)
                else:
                    stack.append(cur.right)
                    stack.append(cur.left)
            return result

        return leaves(root1) == leaves(root2)