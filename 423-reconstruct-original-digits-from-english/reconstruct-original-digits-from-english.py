class Solution:
    def originalDigits(self, s: str) -> str:
        from collections import Counter

        count = Counter(s)

        nums = {
            '0': count['z'],
            '2': count['w'],
            '4': count['u'],
            '6': count['x'],
            '8': count['g'],
            '3': count['h'] - count['g'],
            '5': count['f'] - count['u'],
            '7': count['s'] - count['x'],
            '1': count['o'] - count['z'] - count['w'] - count['u'],
            '9': count['i'] - count['x'] - count['g'] - count['f'] + count['u']
        }

        return ''.join(digit * nums[digit] for digit in sorted(nums))