def influencedNodes(n, edges, k, initial):
    """
    Calculate how many nodes can be influenced within k levels of influence.

    Args:
        n (int): Total number of nodes/people in the network (from 0 to n-1)
        edges (list): List of pairs [u, v] where u can influence v
        k (int): Maximum level of influence (how many layers of influence are allowed)
        initial (int): The node/person where the influence spread starts

    Returns:
        int: Total number of nodes that can be influenced (including initial node)
    """
    pass


print("Social Network Influence Spread Examples:")
print()

# Simple linear example
print("Linear chain example:")
result = influencedNodes(5, [[0, 1], [1, 2], [2, 3], [3, 4]], 2, 0)
print(f"influencedNodes(n=5, k=2, initial=0) = {result} (expected: 3)")
print()

# Tree structure example
print("Tree structure example:")
result = influencedNodes(7, [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]], 2, 0)
print(f"influencedNodes(n=7, k=2, initial=0) = {result} (expected: 7)")
print()

# Edge case example
print("Edge case example (k=0):")
result = influencedNodes(5, [[0, 1], [1, 2], [2, 3], [3, 4]], 0, 0)
print(f"influencedNodes(n=5, k=0, initial=0) = {result} (expected: 1)")
print()
