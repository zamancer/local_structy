# Social Network Influence Spread

Spin off from the classic Leetcode problem: **Social Network Influence Spread**.

The usual problem typically covers the following: Given a graph where nodes represent people, and the edges represent relationships (influence), and given a starting node (an influencer), **how many people can it influence directly or indirectly?**

In this problem, we are presented with a function called `influencedNodes` with the following arguments:

- n: total number of nodes/people in the network (from 0 to n-1).
- edges: a list of pairs [u, v] where u can influence v.
- k: maximum level of influence (how many layers of influence are allowed).
- initial: the node/person where athe influence spread starts.

## Problem Understanding

The key to this problem is correctly interpreting the parameter `k`:

- **k = maximum levels of influence beyond the initial node**
- **k=0**: No influence spread, only the initial node is counted
- **k=1**: Initial node + direct neighbors (1 level of influence)
- **k=2**: Initial node + direct neighbors + neighbors of neighbors (2 levels of influence)

The function returns the **total count of reachable nodes** including the initial node.

## Approach

This problem is solved using **Breadth-First Search (BFS)** with level tracking. BFS is ideal because it explores nodes level by level, making it easy to control the influence depth.

### Algorithm Steps:

1. **Build the graph**: Convert the edge list into an adjacency list for efficient neighbor lookup.

2. **Initialize BFS**:

   - Use a queue to store `(node, current_level)` pairs
   - Use a visited set to avoid counting nodes multiple times
   - Start with the initial node at level 0
   - Initialize count = 1 (for the initial node)

3. **BFS Traversal**:

   - For each node in the queue, check if we can explore its neighbors
   - **Key condition**: Only explore neighbors if `current_level < k`
   - Add unvisited neighbors to queue with `level + 1`
   - Increment count for each newly discovered node

4. **Return the total count** of reachable nodes

### Corrected Implementation

The critical fix was changing the neighbor exploration condition:

**❌ Original (incorrect):**

```python
if neighbor not in visited and level + 1 <= max_level:
```

**✅ Corrected:**

```python
if level < max_level:  # Only explore if we haven't reached max depth
    for neighbor in graph[node]:
        if neighbor not in visited:
```

### Why This Fix Matters

The original code allowed k+1 levels of influence instead of exactly k levels:

- **Original**: k=2 allowed levels 0,1,2 (3 levels total)
- **Corrected**: k=2 allows levels 0,1,2 but stops exploring after level 2 (exactly 2 levels of influence beyond initial)

### Time Complexity: O(V + E)

- V = number of vertices/nodes
- E = number of edges
- Each node and edge is visited at most once

### Space Complexity: O(V)

- For the visited set, queue, and adjacency list

## Example Walkthrough

**Linear chain**: `0 → 1 → 2 → 3 → 4` with `k=2`, initial=0

1. **Level 0**: Node 0 (initial node, count=1)
2. **Level 1**: Node 1 (direct neighbor of 0, count=2)
3. **Level 2**: Node 2 (neighbor of 1, count=3)
4. **Level 3**: Node 3 would be at level 3, but k=2 so we stop

**Result**: 3 nodes total (0,1,2)

**Tree structure**: With k=2, initial=0

```
    0
   / \
  1   2
 /|   |\
3 4   5 6
```

1. **Level 0**: Node 0 (count=1)
2. **Level 1**: Nodes 1,2 (count=3)
3. **Level 2**: Nodes 3,4,5,6 (count=7)

**Result**: 7 nodes total (all nodes)

## Study Notes

### The Bug in My Original Solution

**Problem**: My initial implementation was allowing k+1 levels of influence instead of exactly k levels.

**Root Cause**: Misinterpreting the boundary condition in BFS traversal.

**Original (Incorrect) Code:**

```python
for neighbor in graph[node]:
    if neighbor not in visited and level + 1 <= max_level:
        # This allows nodes at level k, giving us k+1 total levels
```

**What Was Wrong:**

- The condition `level + 1 <= max_level` meant neighbors could be added if their level would be ≤ k
- This created levels 0, 1, 2, ..., k (total of k+1 levels)
- For k=2, I was getting 3 levels of influence instead of 2

**Symptom**: Edge cases like k=0 were probably failing because k=0 was allowing 1 level of influence instead of none.

### The Fix

**Corrected Code:**

```python
if level < max_level:  # Only explore neighbors if current level < k
    for neighbor in graph[node]:
        if neighbor not in visited:
            # Add neighbor at level + 1
```

**Why This Works:**

- We only explore neighbors if the current node's level is less than k
- This ensures we never add nodes beyond level k
- For k=2: we explore levels 0,1 and add nodes at levels 1,2 (exactly 2 levels of influence)

### Key Learning

**The Distinction:**

- **Level of a node**: How far it is from the initial node (0, 1, 2, ...)
- **Levels of influence**: How many steps of influence spread we allow

**Correct Interpretation:**

- k=0: No influence spread (only initial node)
- k=1: 1 level of influence (initial + direct neighbors)
- k=2: 2 levels of influence (initial + neighbors + neighbors of neighbors)

### Debugging Technique Used

1. **Created edge case tests** (k=0, k=1) to expose the boundary condition bug
2. **Manually traced** through simple examples to verify expected vs actual behavior
3. **Identified the specific line** causing the off-by-one error
4. **Fixed the condition** and re-tested to confirm the fix

This type of boundary condition error is common in BFS problems - always double-check what your level limits actually allow!
