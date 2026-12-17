
class Solution:
    def constructMaximumBinaryTree(self, nums):
        if not nums:
            return None

        i=nums.index(max(nums))
        root=TreeNode(nums[i])
        root.left=self.constructMaximumBinaryTree(nums[:i])
        root.right=self.constructMaximumBinaryTree(nums[i+1:])

        return root
