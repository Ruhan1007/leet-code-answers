import heapq

class Solution:
    def mincostToHireWorkers(self, quality: list[int], wage: list[int], k: int) -> float:
        workers = sorted((wage[i] / quality[i], quality[i]) for i in range(len(quality)))
        max_heap = []
        total_quality = 0
        result = float('inf')
        
        for ratio, q in workers:
            heapq.heappush(max_heap, -q)
            total_quality += q
            
            if len(max_heap) > k:
                total_quality += heapq.heappop(max_heap)
            
            if len(max_heap) == k:
                result = min(result, ratio * total_quality)
        
        return result