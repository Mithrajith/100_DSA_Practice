# Z-algorithm for pattern matching
# Problem: Pattern matching using Z-algorithm

def z_algorithm_search(text, pattern):
    """
    Find all occurrences of pattern in text using Z-algorithm.
    
    Args:
        text: Input text
        pattern: Pattern to search
    
    Returns:
        List of starting indices where pattern is found
    """
    # TODO: Implement the solution
    pass

def compute_z_array(s):
    """
    Compute the Z array for the string.
    
    Args:
        s: Input string
    
    Returns:
        Z array
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        ("AABAACAADAABAABA", "AABA"),
        ("ABAAABCDABABCABCABCDAB", "ABCAB"),
        ("hello world", "world")
    ]
    
    for i, (text, pattern) in enumerate(test_cases):
        result = z_algorithm_search(text, pattern)
        print(f"Test case {i+1}: '{text}', pattern='{pattern}' -> {result}")