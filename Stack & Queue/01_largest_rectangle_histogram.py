# Largest rectangle in histogram
# Problem: Find the largest rectangle area in a histogram

def largest_rectangle_area(heights):
    """
    Find the largest rectangle area in a histogram.
    
    Args:
        heights: List of heights representing histogram bars
    
    Returns:
        Maximum rectangle area
    """
    # TODO: Implement the solution using stack
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        [2, 1, 5, 6, 2, 3],
        [2, 4],
        [1, 1, 1, 1]
    ]
    
    for i, heights in enumerate(test_cases):
        result = largest_rectangle_area(heights)
        print(f"Test case {i+1}: {heights} -> {result}")