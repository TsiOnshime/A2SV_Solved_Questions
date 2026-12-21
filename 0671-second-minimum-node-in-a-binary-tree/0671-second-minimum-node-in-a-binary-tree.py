# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findSecondMinimumValue(self, root: TreeNode | None) -> int:
        second = float('inf')

        def findSecond(node):
            nonlocal second
            if not node:
                return 
            
            if node.val > root.val:
                second = min(second, node.val)
                return 
            findSecond(node.left)
            findSecond(node.right)
        
        findSecond(root)
        return second if second != float('inf') else -1


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna