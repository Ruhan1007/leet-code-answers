class Solution:
    def addOneRow(self, root: Optional[TreeNode], val: int, depth: int) -> Optional[TreeNode]:
        if depth == 1:
            newRoot = TreeNode(val)
            newRoot.left = root
            return newRoot

        queue = [root]
        level = 1

        while queue and level < depth - 1:
            for _ in range(len(queue)):
                node = queue.pop(0)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            level += 1

        for node in queue:
            left = TreeNode(val)
            right = TreeNode(val)

            left.left = node.left
            right.right = node.right

            node.left = left
            node.right = right

        return root
