# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def helper(self, root):
        if not root:
            return 0
        
        left_depth= self.helper(root.left)
        right_depth = self.helper(root.right)

        if left_depth==-1 or right_depth==-1:
            return -1

        if abs(left_depth-right_depth)>1:
            return -1
        
        return max(left_depth, right_depth)+1
      
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if self.helper(root) ==-1:
            return False
        else:
            return True
        
