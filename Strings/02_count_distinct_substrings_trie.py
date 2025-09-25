# Count distinct substrings using Trie
# Problem: Count the number of distinct substrings using Trie

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

def count_distinct_substrings(s):
    """
    Count the number of distinct substrings using Trie.
    
    Args:
        s: Input string
    
    Returns:
        Number of distinct substrings
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        "abc",
        "aaa",
        "ababa"
    ]
    
    for i, s in enumerate(test_cases):
        result = count_distinct_substrings(s)
        print(f"Test case {i+1}: '{s}' -> {result}")