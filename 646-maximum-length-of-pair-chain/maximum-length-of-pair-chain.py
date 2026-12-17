
class Solution:
    def findLongestChain(self, pairs):
        pairs.sort(key=lambda x:x[1])
        count=0
        end=float('-inf')
        for a,b in pairs:
            if a>end:
                count+=1
                end=b
        return count
