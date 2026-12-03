class Codec:

    def serialize(self, root):
        values = []
        stack = [root] if root else []

        while stack:
            node = stack.pop()
            values.append(str(node.val))

            if node.right:
                stack.append(node.right)

            if node.left:
                stack.append(node.left)

        return ",".join(values)

    def deserialize(self, data):
        if not data:
            return None

        values = list(map(int, data.split(",")))
        index = 0

        def build(low, high):
            nonlocal index

            if index == len(values):
                return None

            val = values[index]

            if val < low or val > high:
                return None

            index += 1

            node = TreeNode(val)
            node.left = build(low, val - 1)
            node.right = build(val + 1, high)

            return node

        return build(0, 10000)