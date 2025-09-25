# Serialize and deserialize binary tree
# Problem: Serialize and deserialize a binary tree

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Codec:
    def serialize(self, root):
        """
        Encodes a tree to a single string.
        
        Args:
            root: Root of the binary tree
        
        Returns:
            Serialized string representation
        """
        # TODO: Implement serialization
        pass
    
    def deserialize(self, data):
        """
        Decodes your encoded data to tree.
        
        Args:
            data: Serialized string
        
        Returns:
            Root of the deserialized tree
        """
        # TODO: Implement deserialization
        pass

if __name__ == "__main__":
    # Test case
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.right.left = TreeNode(4)
    root.right.right = TreeNode(5)
    
    codec = Codec()
    serialized = codec.serialize(root)
    print(f"Serialized: {serialized}")
    
    deserialized = codec.deserialize(serialized)
    print("Deserialization completed")