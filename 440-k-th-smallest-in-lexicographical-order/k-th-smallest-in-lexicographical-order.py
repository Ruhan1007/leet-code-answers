class Solution:
    def findKthNumber(self, n: int, k: int) -> int:
        curr = 1
        k -= 1

        def count_steps(n, curr, next_node):
            steps = 0

            while curr <= n:
                steps += min(n + 1, next_node) - curr
                curr *= 10
                next_node *= 10

            return steps

        while k > 0:
            steps = count_steps(n, curr, curr + 1)

            if steps <= k:
                curr += 1
                k -= steps
            else:
                curr *= 10
                k -= 1

        return curr