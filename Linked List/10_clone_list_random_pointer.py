# Clone a linked list with next and random pointer
# Problem: Clone a linked list with next and random pointers

class Node:
    def __init__(self, x: int, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random

def clone_list(head):
    """
    Clone a linked list with next and random pointers.
    
    Args:
        head: Head of the original linked list
    
    Returns:
        Head of the cloned linked list
    """
    # TODO: Implement the solution
    pass

def print_list_with_random(head):
    """Helper function to print list with random pointers."""
    current = head
    result = []
    while current:
        random_val = current.random.val if current.random else None
        result.append(f"({current.val}, random->{random_val})")
        current = current.next
    return result

if __name__ == "__main__":
    # Test case: Create a list with random pointers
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
    
    print("Original:", print_list_with_random(node1))
    cloned_head = clone_list(node1)
    print("Cloned:", print_list_with_random(cloned_head))