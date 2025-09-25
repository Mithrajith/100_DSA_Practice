# Minimum insertions to make a string palindrome
# Problem: Find minimum insertions to make a string palindrome

def min_insertions_palindrome(s):
    """
    Find the minimum number of insertions to make a string palindrome.
    
    Args:
        s: Input string
    
    Returns:
        Minimum number of insertions needed
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        "zzazz",
        "mbadm",
        "leetcode"
    ]
    
    for i, s in enumerate(test_cases):
        result = min_insertions_palindrome(s)
        print(f"Test case {i+1}: '{s}' -> {result}")