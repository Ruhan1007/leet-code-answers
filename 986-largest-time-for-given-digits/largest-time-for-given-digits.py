class Solution:
    def largestTimeFromDigits(self, arr: list[int]) -> str:
        best = ""
        for i in range(4):
            for j in range(4):
                if j == i:
                    continue
                for k in range(4):
                    if k == i or k == j:
                        continue
                    l = 6 - i - j - k
                    hour = arr[i] * 10 + arr[j]
                    minute = arr[k] * 10 + arr[l]
                    if hour < 24 and minute < 60:
                        time = f"{hour:02d}:{minute:02d}"
                        if time > best:
                            best = time
        return best