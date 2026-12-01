# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(curr,minval,maxval):
            if not curr:
                return True
            return curr.val>minval and curr.val<maxval and dfs(curr.left,minval,curr.val) and  dfs(curr.right,curr.val,maxval)
        return dfs(root,float('-inf'),float('inf'))