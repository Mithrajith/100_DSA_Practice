# Find the repeating and missing number
# Problem: Find the repeating and missing number in an array

def find_repeating_missing(arr):
    """
    Find the repeating and missing number in an array of size n.
    The array contains numbers from 1 to n, with one number repeating and one missing.
    
    Args:
        arr: List of integers
    
    Returns:
        Tuple (repeating, missing)
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        [3, 1, 2, 5, 3],
        [4, 3, 6, 2, 1, 1],
        [1, 2, 2, 4, 5]
    ]
    
    for i, arr in enumerate(test_cases):
        result = find_repeating_missing(arr)
        print(f"Test case {i+1}: {arr} -> {result}")