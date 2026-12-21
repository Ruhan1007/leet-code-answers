class Solution:
    def fallingSquares(self, positions: List[List[int]]) -> List[int]:
        intervals=[]
        ans=[]
        height=0
        for left,side in positions:
            right=left+side
            base=0
            for l,r,h in intervals:
                if left<r and right>l:
                    base=max(base,h)
            curr=base+side
            intervals.append((left,right,curr))
            height=max(height,curr)
            ans.append(height)
        return ans