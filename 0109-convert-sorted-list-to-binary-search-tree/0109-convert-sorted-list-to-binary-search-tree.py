




























# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        def formBST(head):
            if not head: 
                return 
            if not head.next:
                return TreeNode(head.val)
            
            slow = head
            fast = head
            mid = slow
            while fast != None and fast.next != None:
                mid = slow
                slow = slow.next
                fast = fast.next.next
            
            node = TreeNode(slow.val)

            mid.next = None

            
            node.left = formBST(head)
            node.right = formBST(slow.next)

            return node
        
        return formBST(head)
                

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna