class Solution:
    def maxProfitAssignment(self, difficulty: list[int], profit: list[int], worker: list[int]) -> int:
        jobs = sorted(zip(difficulty, profit))
        worker.sort()
        
        total = 0
        best = 0
        j = 0
        n = len(jobs)
        
        for w in worker:
            while j < n and jobs[j][0] <= w:
                best = max(best, jobs[j][1])
                j += 1
            total += best
        
        return total