# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, root):
        
        if not root:
            return 0,0
        
        left_max_nodes, left_max  = self.helper(root.left)
        right_max_nodes, right_max = self.helper(root.right)
        
        max_len = max(left_max_nodes, right_max_nodes) + 1
        maxi = max(left_max_nodes + right_max_nodes, left_max, right_max) 

        return max_len, maxi
        
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        return self.helper(root)[1]
     
