# String isomorphism
# Problem: Check if two strings are isomorphic

def is_isomorphic(s, t):
    """
    Check if two strings are isomorphic.
    Two strings are isomorphic if characters in s can be replaced to get t.
    
    Args:
        s: First string
        t: Second string
    
    Returns:
        True if strings are isomorphic, False otherwise
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        ("egg", "add"),
        ("foo", "bar"),
        ("paper", "title")
    ]
    
    for i, (s, t) in enumerate(test_cases):
        result = is_isomorphic(s, t)
        print(f"Test case {i+1}: '{s}', '{t}' -> {result}")