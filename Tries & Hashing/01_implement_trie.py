# Implement Trie with insert/search/delete
# Problem: Implement a Trie (Prefix Tree) data structure

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        """Initialize the Trie data structure."""
        self.root = TrieNode()
    
    def insert(self, word):
        """
        Insert a word into the trie.
        
        Args:
            word: Word to insert
        """
        # TODO: Implement insert
        pass
    
    def search(self, word):
        """
        Search for a word in the trie.
        
        Args:
            word: Word to search
        
        Returns:
            True if word exists, False otherwise
        """
        # TODO: Implement search
        pass
    
    def delete(self, word):
        """
        Delete a word from the trie.
        
        Args:
            word: Word to delete
        
        Returns:
            True if word was deleted, False if word didn't exist
        """
        # TODO: Implement delete
        pass
    
    def starts_with(self, prefix):
        """
        Check if any word in the trie starts with the given prefix.
        
        Args:
            prefix: Prefix to check
        
        Returns:
            True if any word starts with prefix, False otherwise
        """
        # TODO: Implement starts_with
        pass

if __name__ == "__main__":
    trie = Trie()
    words = ["apple", "app", "apricot", "banana"]
    
    # Insert words
    for word in words:
        trie.insert(word)
        print(f"Inserted: {word}")
    
    # Search words
    test_words = ["app", "apple", "application", "ban"]
    for word in test_words:
        found = trie.search(word)
        print(f"Search '{word}': {found}")
    
    # Test prefix search
    prefixes = ["app", "ban", "cat"]
    for prefix in prefixes:
        starts = trie.starts_with(prefix)
        print(f"Starts with '{prefix}': {starts}")