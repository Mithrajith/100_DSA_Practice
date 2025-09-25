# KMP (Prefix function)
# Problem: Pattern matching using KMP algorithm

def kmp_search(text, pattern):
    """
    Find all occurrences of pattern in text using KMP algorithm.
    
    Args:
        text: Input text
        pattern: Pattern to search
    
    Returns:
        List of starting indices where pattern is found
    """
    # TODO: Implement the solution
    pass

def compute_lps(pattern):
    """
    Compute the Longest Prefix Suffix (LPS) array for the pattern.
    
    Args:
        pattern: Input pattern
    
    Returns:
        LPS array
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
        result = kmp_search(text, pattern)
        print(f"Test case {i+1}: '{text}', pattern='{pattern}' -> {result}")