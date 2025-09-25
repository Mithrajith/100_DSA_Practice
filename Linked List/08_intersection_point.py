# Find intersection point of two Y-shaped linked lists
# Problem: Find the intersection point of two linked lists

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def get_intersection_node(headA, headB):
    """
    Find the intersection point of two linked lists.
    
    Args:
        headA: Head of first linked list
        headB: Head of second linked list
    
    Returns:
        Intersection node or None if no intersection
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
    # Test case: Create two intersecting lists
    # List A: 4->1->8->4->5
    # List B: 5->6->1->8->4->5
    # Intersection at node with value 8
    
    intersection = ListNode(8)
    intersection.next = ListNode(4)
    intersection.next.next = ListNode(5)
    
    headA = ListNode(4)
    headA.next = ListNode(1)
    headA.next.next = intersection
    
    headB = ListNode(5)
    headB.next = ListNode(6)
    headB.next.next = ListNode(1)
    headB.next.next.next = intersection
    
    result = get_intersection_node(headA, headB)
    print("Intersection node value:", result.val if result else None)