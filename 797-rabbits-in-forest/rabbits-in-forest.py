class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        count = Counter(answers)
        total = 0
        for ans, freq in count.items():
            group_size = ans + 1
            groups = (freq + group_size - 1) // group_size
            total += groups * group_size
        return total