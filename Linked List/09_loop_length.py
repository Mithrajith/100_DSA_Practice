# Find length of loop in linked list
# Problem: Find the length of the loop in a linked list

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def find_loop_length(head):
    """
    Find the length of the loop in a linked list.
    
    Args:
        head: Head of the linked list
    
    Returns:
        Length of the loop, 0 if no loop exists
    """
    # TODO: Implement the solution
    pass

def has_loop(head):
    """Helper function to detect if loop exists using Floyd's algorithm."""
    # TODO: Implement loop detection
    pass

if __name__ == "__main__":
    # Test case: Create a list with a loop of length 3
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head.next.next.next.next = ListNode(5)
    head.next.next.next.next.next = head.next.next  # Loop back to node 3
    
    loop_length = find_loop_length(head)
    print(f"Length of loop: {loop_length}")