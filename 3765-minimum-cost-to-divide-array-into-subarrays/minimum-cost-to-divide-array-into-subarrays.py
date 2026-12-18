class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        ps = [0] * (n + 1)
        pc = [0] * (n + 1)
        for i in range(n):
            ps[i + 1] = ps[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]

        prev = [float('inf')] * (n + 1)
        prev[0] = 0

        ans = float('inf')

        for t in range(1, n + 1):
            curr = [float('inf')] * (n + 1)
            hull = []
            head = 0

            for i in range(t, n + 1):
                j = i - 1
                if prev[j] != float('inf'):
                    m = -pc[j]
                    b = prev[j]
                    while len(hull) - head >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]
                        if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break
                    hull.append((m, b))

                x = ps[i] + k * t

                while head + 1 < len(hull):
                    if hull[head + 1][0] * x + hull[head + 1][1] <= hull[head][0] * x + hull[head][1]:
                        head += 1
                    else:
                        break

                if head < len(hull):
                    curr[i] = x * pc[i] + hull[head][0] * x + hull[head][1]

            ans = min(ans, curr[n])
            prev = curr

        return ans
