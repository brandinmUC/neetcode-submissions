# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        m_sum = float("-inf")

        # return max path sum w/o split
        def dfs(node):
            nonlocal m_sum
            if not node:
                return 0
            
            l, r = max(dfs(node.left), 0), max(dfs(node.right), 0)

            # compute max path sum with a split
            m_sum = max(m_sum, node.val + l + r)

            return node.val + max(l, r)

        dfs(root)
        return m_sum
