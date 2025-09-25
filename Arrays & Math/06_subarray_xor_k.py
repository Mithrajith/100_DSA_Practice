# Subarray with XOR = K
# Problem: Find subarrays with XOR equal to K

def subarray_xor_k(arr, k):
    """
    Count the number of subarrays with XOR equal to K.
    
    Args:
        arr: List of integers
        k: Target XOR value
    
    Returns:
        Number of subarrays with XOR = K
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([4, 2, 2, 6, 4], 6),
        ([5, 6, 7, 8, 9], 5),
        ([1, 2, 3, 4], 4)
    ]
    
    for i, (arr, k) in enumerate(test_cases):
        result = subarray_xor_k(arr, k)
        print(f"Test case {i+1}: {arr}, k={k} -> {result}")