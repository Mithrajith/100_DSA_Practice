# Longest subarray with 0 sum
# Problem: Find the longest subarray with sum equal to 0

def longest_subarray_zero_sum(arr):
    """
    Find the length of the longest subarray with sum equal to 0.
    
    Args:
        arr: List of integers
    
    Returns:
        Length of the longest subarray with sum 0
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        [15, -2, 2, -8, 1, 7, 10, 23],
        [1, 0, -1, 0, 1],
        [1, 2, 3, 4, 5]
    ]
    
    for i, arr in enumerate(test_cases):
        result = longest_subarray_zero_sum(arr)
        print(f"Test case {i+1}: {arr} -> {result}")