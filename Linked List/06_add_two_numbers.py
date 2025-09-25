# Add two numbers represented by linked lists
# Problem: Add two numbers represented by linked lists

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def add_two_numbers(l1, l2):
    """
    Add two numbers represented by linked lists.
    
    Args:
        l1: First number as linked list (digits in reverse order)
        l2: Second number as linked list (digits in reverse order)
    
    Returns:
        Sum as linked list (digits in reverse order)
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
    # Test case: 342 + 465 = 807 (represented as [2,4,3] + [5,6,4] = [7,0,8])
    l1 = ListNode(2)
    l1.next = ListNode(4)
    l1.next.next = ListNode(3)
    
    l2 = ListNode(5)
    l2.next = ListNode(6)
    l2.next.next = ListNode(4)
    
    result = add_two_numbers(l1, l2)
    print("Sum:", print_list(result))