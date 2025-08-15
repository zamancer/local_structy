from collections import deque


# Main function
def influencedNodes(n, edges, k, initial):
    # Paso 1: Construir el grafo como diccionario
    graph = {i: [] for i in range(n)}
    for u, v in edges:
        graph[u].append(v)

    # Paso 2: Llamar a BFS separado
    return bfs_influence(graph, k, initial)


def bfs_influence(graph, max_level, start_node):
    visited = set()
    visited.add(start_node)

    queue = deque()
    queue.append((start_node, 0))  # (node, current_level)

    count = 1  # Count the initial node

    while queue:
        node, level = queue.popleft()

        # Only explore neighbors if we haven't reached max influence depth
        if level < max_level:
            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, level + 1))
                    count += 1

    return count


# Example 1: Linear influence chain
# Graph: 0 → 1 → 2 → 3 → 4
# k=2 means: level 0 (node 0) + 2 levels of influence (nodes 1,2)
n = 5
edges = [[0, 1], [1, 2], [2, 3], [3, 4]]
k = 2
initial = 0
result = influencedNodes(n, edges, k, initial)
print(f"Example 1: Linear chain, k={k}, start={initial}")
print(f"  Expected: 3 nodes (0→1→2), Got: {result}")
print()

# Example 2: Tree structure with branching
# Graph:     0
#           / \
#          1   2
#         /|   |\
#        3 4   5 6
# k=2 means: level 0 (node 0) + 2 levels of influence (all other nodes)
n = 7
edges = [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]]
k = 2
initial = 0
result = influencedNodes(n, edges, k, initial)
print(f"Example 2: Tree structure, k={k}, start={initial}")
print(f"  Expected: 7 nodes (all), Got: {result}")
print()

# Example 3: Limited influence depth
# Graph: 0 → 1 → 2 → 3 → 4 → 5
# k=3 means: node 0 + 3 levels (nodes 1,2,3)
n = 6
edges = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]
k = 3
initial = 0
result = influencedNodes(n, edges, k, initial)
print(f"Example 3: Limited depth, k={k}, start={initial}")
print(f"  Expected: 4 nodes (0→1→2→3), Got: {result}")
print()

# Example 4: Isolated node (no outgoing edges)
# Graph: 0   1 → 2 → 3
# k=5 means: only node 0 can be reached
n = 4
edges = [[1, 2], [2, 3]]
k = 5
initial = 0
result = influencedNodes(n, edges, k, initial)
print(f"Example 4: Isolated node, k={k}, start={initial}")
print(f"  Expected: 1 node (only 0), Got: {result}")
print()

# Example 5: Complex network with multiple paths
# Multiple paths to same nodes, cycles possible
n = 6
edges = [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4], [4, 5], [1, 5]]
k = 3
initial = 0
result = influencedNodes(n, edges, k, initial)
print(f"Example 5: Complex network, k={k}, start={initial}")
print(f"  Expected: 6 nodes (all reachable), Got: {result}")
print()

# Edge case tests
print("Edge Case Tests:")

# k=0: No influence spread
n = 5
edges = [[0, 1], [1, 2], [2, 3], [3, 4]]
result = influencedNodes(n, edges, 0, 0)
print(f"  k=0: Expected 1 (only initial), Got: {result}")

# k=1: One level of influence
result = influencedNodes(n, edges, 1, 0)
print(f"  k=1: Expected 2 (initial + neighbors), Got: {result}")

# Very large k
result = influencedNodes(n, edges, 100, 0)
print(f"  k=100: Expected 5 (all nodes), Got: {result}")
