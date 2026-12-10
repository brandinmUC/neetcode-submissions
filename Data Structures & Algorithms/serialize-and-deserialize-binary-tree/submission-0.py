# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        data = ""
        
        def dfs(root):
            nonlocal data
            if not root:
                data += "N/"
                return 
            data += str(root.val) + "/"
            dfs(root.left)
            dfs(root.right)

        dfs(root)
        return data
                
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        l = data.split("/")
        self.i = 0

        def dfs():      
            v = l[self.i]
            if v == "N":
                self.i += 1
                return
            node = TreeNode(int(l[self.i]))
            self.i += 1
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()
            