# Count inversions in an array
# Problem: Count the number of inversions in an array

def count_inversions(arr):
    """
    Count the number of inversions in an array.
    An inversion is when arr[i] > arr[j] and i < j.
    
    Args:
        arr: List of integers
    
    Returns:
        Number of inversions
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        [2, 4, 1, 3, 5],
        [5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5]
    ]
    
    for i, arr in enumerate(test_cases):
        result = count_inversions(arr)
        print(f"Test case {i+1}: {arr} -> {result}")