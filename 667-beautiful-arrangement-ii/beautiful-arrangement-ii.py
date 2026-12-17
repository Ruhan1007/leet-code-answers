
class Solution:
    def constructArray(self, n, k):
        res=[]
        left=1
        right=k+1

        while left<=right:
            res.append(left)
            left+=1
            if left<=right:
                res.append(right)
                right-=1

        for i in range(k+2,n+1):
            res.append(i)

        return res
