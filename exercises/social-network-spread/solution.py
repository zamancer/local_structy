from collections import deque


def influencedNodes(n, edges, k, initial):
    # Step 1: Build the graph as a dictionary
    graph = {i: [] for i in range(n)}
    for u, v in edges:
        graph[u].append(v)

    # Step 2: Call separate BFS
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
