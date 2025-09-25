# Sliding window maximum
# Problem: Find maximum in each sliding window of size k

from collections import deque

def max_sliding_window(nums, k):
    """
    Find the maximum in each sliding window of size k.
    
    Args:
        nums: List of integers
        k: Window size
    
    Returns:
        List of maximum values in each window
    """
    # TODO: Implement the solution using deque
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 3, -1, -3, 5, 3, 6, 7], 3),
        ([1], 1),
        ([1, -1], 1)
    ]
    
    for i, (nums, k) in enumerate(test_cases):
        result = max_sliding_window(nums, k)
        print(f"Test case {i+1}: {nums}, k={k} -> {result}")