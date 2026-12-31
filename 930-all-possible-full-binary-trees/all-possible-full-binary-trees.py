class Solution:
    def allPossibleFBT(self, n: int) -> list[TreeNode]:
        memo = {}

        def build(size):
            if size in memo:
                return memo[size]
            if size == 1:
                return [TreeNode(0)]

            result = []
            for left_size in range(1, size, 2):
                right_size = size - 1 - left_size
                for left in build(left_size):
                    for right in build(right_size):
                        root = TreeNode(0)
                        root.left = left
                        root.right = right
                        result.append(root)

            memo[size] = result
            return result

        return build(n) if n % 2 == 1 else []