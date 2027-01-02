class Solution:
    def isCompleteTree(self, root) -> bool:
        queue = [root]
        i = 0
        seen_none = False

        while i < len(queue):
            node = queue[i]
            i += 1

            if node is None:
                seen_none = True
            else:
                if seen_none:
                    return False
                queue.append(node.left)
                queue.append(node.right)

        return True