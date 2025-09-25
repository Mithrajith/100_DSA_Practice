# Reverse nodes in k-group
# Problem: Reverse nodes of a linked list k at a time

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_k_group(head, k):
    """
    Reverse nodes of a linked list k at a time.
    
    Args:
        head: Head of the linked list
        k: Group size for reversal
    
    Returns:
        Head of the modified linked list
    """
    # TODO: Implement the solution
    pass

def print_list(head):
    """Helper function to print the linked list."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result

if __name__ == "__main__":
    # Test case: 1->2->3->4->5, k=2
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head.next.next.next.next = ListNode(5)
    
    print("Original:", print_list(head))
    result = reverse_k_group(head, 2)
    print("After reverse k=2:", print_list(result))