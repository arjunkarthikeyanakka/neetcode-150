# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        '''
        best of left and right subtree's height at each node and a global var
        maximizing the sum of left and right subtrees heights. 
        '''
        ans=0
        def dfs(x):
            nonlocal ans
            if not x:
                return 0
            l=dfs(x.left)
            r=dfs(x.right)
            ans=max(ans,l+r)
            return max(l,r)+1
        dfs(root)
        return ans