
class Solution:
    def findMaxAverage(self, nums, k):
        total=sum(nums[:k])
        maxi=total

        for i in range(k,len(nums)):
            total+=nums[i]-nums[i-k]
            maxi=max(maxi,total)

        return maxi/k
