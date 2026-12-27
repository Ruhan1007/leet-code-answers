class Solution:
    def ambiguousCoordinates(self, s: str) -> list[str]:
        def valid_numbers(t):
            res = []
            n = len(t)
            for i in range(1, n + 1):
                left = t[:i]
                right = t[i:]
                if len(left) > 1 and left[0] == '0':
                    continue
                if not right:
                    res.append(left)
                else:
                    if right[-1] == '0':
                        continue
                    res.append(left + '.' + right)
            return res
        
        s = s[1:-1]
        result = []
        n = len(s)
        for i in range(1, n):
            left_part = s[:i]
            right_part = s[i:]
            left_nums = valid_numbers(left_part)
            right_nums = valid_numbers(right_part)
            for l in left_nums:
                for r in right_nums:
                    result.append(f"({l}, {r})")
        return result