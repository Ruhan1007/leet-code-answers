from collections import deque

class CBTInserter:
    def __init__(self, root):
        self.root = root
        self.candidates = deque()
        queue = deque([root])

        while queue:
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
            if not node.left or not node.right:
                self.candidates.append(node)

    def insert(self, v: int) -> int:
        parent = self.candidates[0]
        new_node = TreeNode(v)

        if not parent.left:
            parent.left = new_node
        else:
            parent.right = new_node
            self.candidates.popleft()

        self.candidates.append(new_node)
        return parent.val

    def get_root(self):
        return self.root