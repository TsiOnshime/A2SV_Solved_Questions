# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        l = 0
        r = len(nums) - 1

        def formBST(l, r):
            if l > r:
                return None
            mid = l + (r - l)//2
            root = TreeNode(nums[mid])
            root.left = formBST(l, mid - 1)
            root.right = formBST(mid + 1, r)

            return root
        return formBST(l, r)
         




# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna