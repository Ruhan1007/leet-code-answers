class Solution:
    def getMaxRepetitions(self, s1: str, n1: int, s2: str, n2: int) -> int:
        index = 0
        count = 0
        seen = {}

        for i in range(n1):
            if index in seen:
                prev_i, prev_count = seen[index]

                cycle_len = i - prev_i
                cycle_count = count - prev_count

                remaining = n1 - i
                cycles = remaining // cycle_len

                count += cycles * cycle_count
                i += cycles * cycle_len

                remaining %= cycle_len

                for _ in range(remaining):
                    for ch in s1:
                        if ch == s2[index]:
                            index += 1
                            if index == len(s2):
                                index = 0
                                count += 1

                return count // n2

            seen[index] = (i, count)

            for ch in s1:
                if ch == s2[index]:
                    index += 1
                    if index == len(s2):
                        index = 0
                        count += 1

        return count // n2