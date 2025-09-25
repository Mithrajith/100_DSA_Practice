# Sort linked list in O(n log n) time
# Problem: Sort a linked list using merge sort

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def sort_list(head):
    """
    Sort a linked list in O(n log n) time using merge sort.
    
    Args:
        head: Head of the linked list
    
    Returns:
        Head of the sorted linked list
    """
    # TODO: Implement the solution
    pass

def merge_two_lists(l1, l2):
    """Helper function to merge two sorted lists."""
    # TODO: Implement merge function
    pass

def get_middle(head):
    """Helper function to find the middle of the list."""
    # TODO: Implement middle finding logic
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
    # Test case: [4,2,1,3]
    head = ListNode(4)
    head.next = ListNode(2)
    head.next.next = ListNode(1)
    head.next.next.next = ListNode(3)
    
    print("Original:", print_list(head))
    sorted_head = sort_list(head)
    print("Sorted:", print_list(sorted_head))