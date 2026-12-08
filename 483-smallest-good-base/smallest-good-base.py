class Solution:
    def smallestGoodBase(self, n: str) -> str:
        num = int(n)

        for m in range(num.bit_length(), 1, -1):
            left, right = 2, int(num ** (1 / (m - 1))) + 1

            while left <= right:
                k = (left + right) // 2
                total = 1
                curr = 1

                for _ in range(m - 1):
                    curr *= k
                    total += curr
                    if total > num:
                        break

                if total == num:
                    return str(k)
                elif total < num:
                    left = k + 1
                else:
                    right = k - 1

        return str(num - 1)
