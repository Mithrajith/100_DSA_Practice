# Dijkstra's algorithm
# Problem: Find shortest paths from source to all vertices

import heapq
from collections import defaultdict

def dijkstra(graph, start):
    """
    Find shortest paths from start vertex to all other vertices using Dijkstra's algorithm.
    
    Args:
        graph: Graph represented as adjacency list {node: [(neighbor, weight), ...]}
        start: Starting vertex
    
    Returns:
        Dictionary of shortest distances from start to all vertices
    """
    # TODO: Implement Dijkstra's algorithm
    pass

if __name__ == "__main__":
    # Test case
    graph = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 1), ('D', 5)],
        'C': [('D', 8), ('E', 10)],
        'D': [('E', 2)],
        'E': []
    }
    
    distances = dijkstra(graph, 'A')
    print("Shortest distances from A:", distances)