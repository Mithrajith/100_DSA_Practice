# Longest common subsequence
# Problem: Find the longest common subsequence between two strings

def longest_common_subsequence(text1, text2):
    """
    Find the length of the longest common subsequence.
    
    Args:
        text1: First string
        text2: Second string
    
    Returns:
        Length of the longest common subsequence
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        ("abcde", "ace"),
        ("abc", "abc"),
        ("abc", "def")
    ]
    
    for i, (text1, text2) in enumerate(test_cases):
        result = longest_common_subsequence(text1, text2)
        print(f"Test case {i+1}: '{text1}', '{text2}' -> {result}")