# Maximum product subarray
# Problem: Find the maximum product of a contiguous subarray

def max_product_subarray(nums):
    """
    Find the maximum product of a contiguous subarray.
    
    Args:
        nums: List of integers
    
    Returns:
        Maximum product
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        [2, 3, -2, 4],
        [-2, 0, -1],
        [-2, 3, -4]
    ]
    
    for i, nums in enumerate(test_cases):
        result = max_product_subarray(nums)
        print(f"Test case {i+1}: {nums} -> {result}")