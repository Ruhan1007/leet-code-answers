class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        if sum(nums)%k:
            return False
        target=sum(nums)//k
        nums.sort(reverse=True)
        if nums[0]>target:
            return False
        used=[False]*len(nums)
        def dfs(start,k,total):
            if k==1:
                return True
            if total==target:
                return dfs(0,k-1,0)
            prev=-1
            for i in range(start,len(nums)):
                if not used[i] and nums[i]!=prev and total+nums[i]<=target:
                    used[i]=True
                    if dfs(i+1,k,total+nums[i]):
                        return True
                    used[i]=False
                    prev=nums[i]
                    if total==0:
                        return False
            return False
        return dfs(0,k,0)