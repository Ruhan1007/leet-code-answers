class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = list(Counter(tasks).values())
        maximum = max(freq)
        count = freq.count(maximum)
        return max(len(tasks), (maximum - 1) * (n + 1) + count)
