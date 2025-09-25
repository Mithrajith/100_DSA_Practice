# Maximum XOR of two numbers in an array
# Problem: Find the maximum XOR of any two numbers in an array

def max_xor_pair(arr):
    """
    Find the maximum XOR of any two numbers in an array.
    
    Args:
        arr: List of integers
    
    Returns:
        Maximum XOR value
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        [3, 10, 5, 25, 2, 8],
        [1, 2, 3, 4],
        [8, 1, 2, 12]
    ]
    
    for i, arr in enumerate(test_cases):
        result = max_xor_pair(arr)
        print(f"Test case {i+1}: {arr} -> {result}")