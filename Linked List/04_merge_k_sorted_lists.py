# Merge k sorted linked lists
# Problem: Merge k sorted linked lists into one sorted list

import heapq

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def merge_k_lists(lists):
    """
    Merge k sorted linked lists.
    
    Args:
        lists: List of k sorted linked lists
    
    Returns:
        Head of the merged sorted linked list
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
    # Test case: [1,4,5], [1,3,4], [2,6]
    list1 = ListNode(1)
    list1.next = ListNode(4)
    list1.next.next = ListNode(5)
    
    list2 = ListNode(1)
    list2.next = ListNode(3)
    list2.next.next = ListNode(4)
    
    list3 = ListNode(2)
    list3.next = ListNode(6)
    
    lists = [list1, list2, list3]
    result = merge_k_lists(lists)
    print("Merged list:", print_list(result))