# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        '''
        Time: O(N) where N is no of nodes in the tree - have to switch the children of each node so need to process each node
        Space: O(H) where H is the height of the tree - for my implementation using dfs recursion as the call stack will be as long as the max height of the tree 
        '''
        if root is None:
            return
        temp = root.left
        root.left = root.right
        root.right = temp
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root