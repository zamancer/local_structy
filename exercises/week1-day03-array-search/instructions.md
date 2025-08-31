# Day 3: Array Search Operations

## Objective

Master essential array search patterns that appear frequently in coding interviews, focusing on finding elements, indices, and relationships between elements.

## Background

Search operations are fundamental to array manipulation. Today you'll practice the most common search patterns: finding single elements, multiple occurrences, closest matches, and element pairs. These patterns form the foundation for more complex algorithms.

## Exercises to Implement

### 1. `find_all_indices(arr, target)`

Find all indices where the target element appears in the array.

**Parameters:**

- `arr`: List of integers
- `target`: Integer to search for

**Returns:**

- List of indices where target appears (empty list if not found)

**Examples:**

```python
find_all_indices([1,2,3,2,4,2,5], 2)        # [1,3,5]
find_all_indices([1,1,1,1], 1)              # [0,1,2,3]
find_all_indices([1,2,3,4,5], 6)            # []
find_all_indices([], 1)                     # []
find_all_indices([5], 5)                    # [0]
```

### 2. `two_sum_indices(arr, target)`

Find indices of two numbers that add up to the target sum.

**Parameters:**

- `arr`: List of integers
- `target`: Integer target sum

**Returns:**

- Tuple of two indices (i, j) where arr[i] + arr[j] == target and i < j
- Return None if no such pair exists
- If multiple pairs exist, return the first pair found

**Examples:**

```python
two_sum_indices([2,7,11,15], 9)             # (0,1) because arr[0] + arr[1] = 2 + 7 = 9
two_sum_indices([3,2,4], 6)                 # (1,2) because arr[1] + arr[2] = 2 + 4 = 6
two_sum_indices([3,3], 6)                   # (0,1) because arr[0] + arr[1] = 3 + 3 = 6
two_sum_indices([1,2,3], 7)                 # None (no pair sums to 7)
two_sum_indices([1], 1)                     # None (need at least 2 elements)
```

### 3. `closest_element(arr, target)`

Find the element in the array closest to the target value.

**Parameters:**

- `arr`: List of integers (non-empty)
- `target`: Integer target value

**Returns:**

- Integer that is closest to target
- If multiple elements have same distance, return the first one found
- If array is empty, return None

**Examples:**

```python
closest_element([1,3,7,9,12], 8)            # 7 (distance 1, closer than 9 with distance 1)
closest_element([1,3,7,9,12], 10)           # 9 (distance 1)
closest_element([5,5,5], 3)                 # 5 (all same distance)
closest_element([1,10], 5)                  # 1 or 10 (both distance 4, return first found)
closest_element([-5,-2,3,8], 0)             # -2 (distance 2)
```

### 4. `find_peak_element(arr)`

Find any peak element in the array. A peak element is greater than its neighbors.

**Parameters:**

- `arr`: List of integers

**Returns:**

- Index of any peak element
- For edge elements, only compare with one neighbor
- If array has only one element, return 0
- Return -1 if array is empty

**Examples:**

```python
find_peak_element([1,2,3,1])                # 2 (element 3 at index 2 is peak)
find_peak_element([1,2,1,3,5,6,4])          # 1 or 5 (elements 2 or 6 are peaks)
find_peak_element([1,2,3,4,5])              # 4 (last element is peak)
find_peak_element([5,4,3,2,1])              # 0 (first element is peak)
find_peak_element([1])                      # 0 (single element is peak)
find_peak_element([])                       # -1 (empty array)
```

### 5. `search_range(arr, target)`

Find the starting and ending position of target in a sorted array.

**Parameters:**

- `arr`: Sorted list of integers (may contain duplicates)
- `target`: Integer to search for

**Returns:**

- Tuple (start_index, end_index) of target's range
- Return (-1, -1) if target is not found
- If target appears once, start_index == end_index

**Examples:**

```python
search_range([5,7,7,8,8,10], 8)             # (3,4)
search_range([5,7,7,8,8,10], 6)             # (-1,-1)
search_range([1,2,3,3,3,4,5], 3)            # (2,4)
search_range([1], 1)                        # (0,0)
search_range([], 0)                         # (-1,-1)
```

### 6. `find_missing_number(arr, n)`

Find the missing number in an array containing n-1 unique numbers from range [0, n].

**Parameters:**

- `arr`: List of integers containing n-1 unique numbers from [0, n]
- `n`: Integer representing the upper bound of the range

**Returns:**

- The missing number from the range [0, n]

**Examples:**

```python
find_missing_number([3,0,1], 3)             # 2
find_missing_number([0,1], 2)               # 2
find_missing_number([9,6,4,2,3,5,7,0,1], 9) # 8
find_missing_number([0], 1)                 # 1
find_missing_number([], 0)                  # 0
```

## Success Criteria

- Use appropriate loop patterns for each search type
- Handle edge cases (empty arrays, single elements, not found)
- Understand when to use `enumerate()` vs `range(len())`
- Apply early termination when appropriate
- Use built-in methods like `arr.index()` when suitable vs manual search

## Practice Tips

1. **Index Tracking**: Use `enumerate(arr)` when you need both value and index
2. **Early Return**: Exit loops as soon as you find what you're looking for
3. **Edge Cases**: Always test with empty arrays, single elements, and target not found
4. **Distance Calculation**: Use `abs(value - target)` for closest element problems
5. **Range Problems**: For sorted arrays, consider binary search approaches (though not required)

## Time Goals

- **First attempt**: 25-30 minutes
- **Target speed**: 10-12 minutes
- **Mastery speed**: 4-6 minutes
