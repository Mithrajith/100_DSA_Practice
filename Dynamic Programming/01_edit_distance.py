# Edit distance
# Problem: Find the minimum edit distance between two strings

def min_distance(word1, word2):
    """
    Find the minimum edit distance (Levenshtein distance) between two strings.
    Operations allowed: insert, delete, replace
    
    Args:
        word1: First string
        word2: Second string
    
    Returns:
        Minimum number of operations needed
    """
    # TODO: Implement the solution using dynamic programming
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        ("horse", "ros"),
        ("intention", "execution"),
        ("", "a")
    ]
    
    for i, (word1, word2) in enumerate(test_cases):
        result = min_distance(word1, word2)
        print(f"Test case {i+1}: '{word1}' -> '{word2}' = {result}")