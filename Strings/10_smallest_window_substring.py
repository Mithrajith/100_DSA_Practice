# Smallest window containing all characters of another string
# Problem: Find the smallest window in string s which contains all characters of string t

def min_window(s, t):
    """
    Find the minimum window substring in s that contains all characters of t.
    
    Args:
        s: Source string
        t: Target string
    
    Returns:
        Minimum window substring
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        ("ADOBECODEBANC", "ABC"),
        ("a", "a"),
        ("a", "aa")
    ]
    
    for i, (s, t) in enumerate(test_cases):
        result = min_window(s, t)
        print(f"Test case {i+1}: '{s}', '{t}' -> '{result}'")