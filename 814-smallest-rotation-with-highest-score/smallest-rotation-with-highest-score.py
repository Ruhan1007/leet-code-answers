class Solution:
    def bestRotation(self, nums):
        n = len(nums)
        change = [0] * n

        for i, num in enumerate(nums):
            change[(i - num + 1) % n] -= 1
            change[(i + 1) % n] += 1

        score = sum(1 for i, num in enumerate(nums) if num <= i)

        max_score = score
        ans = 0

        for k in range(1, n):
            score += change[k]

            if score > max_score:
                max_score = score
                ans = k

        return ans