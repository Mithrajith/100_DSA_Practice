# Trapping rain water
# Problem: Calculate how much rain water can be trapped

def trap_rain_water(height):
    """
    Calculate the amount of rain water that can be trapped.
    
    Args:
        height: List of heights representing elevation map
    
    Returns:
        Amount of water that can be trapped
    """
    # TODO: Implement the solution
    pass

if __name__ == "__main__":
    # Test cases
    test_cases = [
        [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],
        [4, 2, 0, 3, 2, 5],
        [3, 0, 2, 0, 4]
    ]
    
    for i, height in enumerate(test_cases):
        result = trap_rain_water(height)
        print(f"Test case {i+1}: {height} -> {result}")