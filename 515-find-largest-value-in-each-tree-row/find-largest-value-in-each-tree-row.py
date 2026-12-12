class Solution:
    def largestValues(self, root):
        if not root:
            return []

        result = []
        queue = deque([root])

        while queue:
            maximum = float('-inf')

            for _ in range(len(queue)):
                node = queue.popleft()
                maximum = max(maximum, node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            result.append(maximum)

        return result