# Copy list with random pointer (Deep Copy)
# Problem: Deep copy a linked list with random pointers

class Node:
    def __init__(self, x: int, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random

def copy_random_list(head):
    """
    Create a deep copy of a linked list with random pointers.
    
    Args:
        head: Head of the original linked list
    
    Returns:
        Head of the copied linked list
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test case: Create a simple list with random pointers
    node1 = Node(7)
    node2 = Node(13)
    node3 = Node(11)
    node4 = Node(10)
    node5 = Node(1)
    
    # Set next pointers
    node1.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = node5
    
    # Set random pointers
    node1.random = None
    node2.random = node1
    node3.random = node5
    node4.random = node3
    node5.random = node1
    
    copied_head = copy_random_list(node1)
    print("Deep copy completed")