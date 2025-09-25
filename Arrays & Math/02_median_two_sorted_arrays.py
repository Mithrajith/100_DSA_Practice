# Median of two sorted arrays
# Problem: Find the median of two sorted arrays

def find_median_sorted_arrays(nums1, nums2):
    """
    Find the median of two sorted arrays.
    
    Args:
        nums1: First sorted array
        nums2: Second sorted array
    
    Returns:
        Median value
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 3], [2]),
        ([1, 2], [3, 4]),
        ([0, 0], [0, 0])
    ]
    
    for i, (nums1, nums2) in enumerate(test_cases):
        result = find_median_sorted_arrays(nums1, nums2)
        print(f"Test case {i+1}: {nums1}, {nums2} -> {result}")