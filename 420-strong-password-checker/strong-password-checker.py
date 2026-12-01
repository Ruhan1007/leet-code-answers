class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)

        missing = 3 - sum([
            any(c.islower() for c in password),
            any(c.isupper() for c in password),
            any(c.isdigit() for c in password)
        ])

        replace = 0
        ones = 0
        twos = 0
        i = 2

        while i < n:
            if password[i] == password[i - 1] == password[i - 2]:
                j = i

                while j < n and password[j] == password[i]:
                    j += 1

                length = j - i + 2
                replace += length // 3

                if length % 3 == 0:
                    ones += 1
                elif length % 3 == 1:
                    twos += 1

                i = j
            else:
                i += 1

        if n < 6:
            return max(missing, 6 - n)

        if n <= 20:
            return max(missing, replace)

        delete = n - 20

        replace -= min(replace, ones, delete)
        replace -= min(replace, twos, max(0, delete - ones) // 2)
        replace -= max(0, delete - ones - 2 * twos) // 3

        return delete + max(missing, replace)