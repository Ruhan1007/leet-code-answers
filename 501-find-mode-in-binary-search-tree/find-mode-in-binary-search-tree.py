class Solution:
    def findMode(self, root):
        count = {}

        def inorder(node):
            if not node:
                return

            inorder(node.left)
            count[node.val] = count.get(node.val, 0) + 1
            inorder(node.right)

        inorder(root)

        max_count = max(count.values())

        return [key for key, value in count.items() if value == max_count]