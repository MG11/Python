# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def isValidBSTHelper(self, root, maxValue, minValue):
        if(root is None):
            return True
        if root.val >= maxValue or root.val <= minValue:
            return False
        return self.isValidBSTHelper(root.left, root.val, minValue) and self.isValidBSTHelper(root.right, maxValue, root.val)

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if(root == None):
            return True
        max_size = sys.maxsize
        min_size = -sys.maxsize - 1
        return self.isValidBSTHelper(root, max_size, min_size)
