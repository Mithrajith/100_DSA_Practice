# Count number of subarrays with given sum
# Problem: Count the number of subarrays with a given sum

def count_subarrays_with_sum(arr, target_sum):
    """
    Count the number of subarrays with a given sum.
    
    Args:
        arr: List of integers
        target_sum: Target sum
    
    Returns:
        Number of subarrays with the target sum
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 1, 1], 2),
        ([1, 2, 3], 3),
        ([10, 2, -2, -20, 10], -10)
    ]
    
    for i, (arr, target_sum) in enumerate(test_cases):
        result = count_subarrays_with_sum(arr, target_sum)
        print(f"Test case {i+1}: {arr}, sum={target_sum} -> {result}")