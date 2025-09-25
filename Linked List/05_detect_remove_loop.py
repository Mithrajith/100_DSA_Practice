# Detect and remove loop
# Problem: Detect and remove loop in a linked list

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def detect_and_remove_loop(head):
    """
    Detect and remove loop in a linked list.
    
    Args:
        head: Head of the linked list
    
    Returns:
        True if loop was found and removed, False otherwise
    """
    # TODO: Implement the solution
    pass

def has_loop(head):
    """Helper function to check if list has a loop."""
    # TODO: Implement loop detection
    pass

def print_list(head, max_nodes=10):
    """Helper function to print the linked list."""
    result = []
    current = head
    count = 0
    while current and count < max_nodes:
        result.append(current.val)
        current = current.next
        count += 1
    return result

if __name__ == "__main__":
    # Test case: Create a list with a loop
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head.next.next.next.next = head.next  # Create loop
    
    print("Loop detected:", has_loop(head))
    detect_and_remove_loop(head)
    print("After removing loop:", print_list(head))