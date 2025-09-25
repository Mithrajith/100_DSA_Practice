# Longest substring without repeating characters
# Problem: Find the length of the longest substring without repeating characters

def longest_substring_without_repeating(s):
    """
    Find the length of the longest substring without repeating characters.
    
    Args:
        s: Input string
    
    Returns:
        Length of the longest substring without repeating characters
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        "abcabcbb",
        "bbbbb",
        "pwwkew",
        ""
    ]
    
    for i, s in enumerate(test_cases):
        result = longest_substring_without_repeating(s)
        print(f"Test case {i+1}: '{s}' -> {result}")