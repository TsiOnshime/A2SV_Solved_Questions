# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumRootToLeaf(self, root: TreeNode | None) -> int:
        _sum = 0
        def change_binary_to_decimal(binary):
            
            binary = "".join(binary)
            
            n = len(binary)
            decimal = 0

            for i in range(n):
                if int(binary[i]) ==  1:
                    decimal += 2 ** (n - i - 1)

            return decimal
            
        def sum_nums(root, binary):
            nonlocal _sum

            if not root:
                return

            binary.append(str(root.val))

            if not root.left and not root.right:
                _sum += change_binary_to_decimal(binary)
                binary.pop()
                return

            sum_nums(root.left, binary)
            sum_nums(root.right, binary)

            binary.pop()

        sum_nums(root, [])
        return _sum




# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna