# Longest palindromic subsequence
# Problem: Find the longest palindromic subsequence in a string

def longest_palindromic_subsequence(s):
    """
    Find the length of the longest palindromic subsequence.
    
    Args:
        s: Input string
    
    Returns:
        Length of the longest palindromic subsequence
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        "bbbab",
        "cbbd",
        "racecar"
    ]
    
    for i, s in enumerate(test_cases):
        result = longest_palindromic_subsequence(s)
        print(f"Test case {i+1}: '{s}' -> {result}")