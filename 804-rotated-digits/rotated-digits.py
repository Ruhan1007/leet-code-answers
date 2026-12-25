class Solution:
    def rotatedDigits(self, n: int) -> int:
        rotate = {'0': '0', '1': '1', '8': '8', '2': '5', '5': '2', '6': '9', '9': '6'}
        count = 0
        for i in range(1, n + 1):
            s = str(i)
            rotated = []
            valid = True
            for ch in s:
                if ch not in rotate:
                    valid = False
                    break
                rotated.append(rotate[ch])
            if valid and ''.join(rotated) != s:
                count += 1
        return count