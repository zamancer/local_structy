# Day 2: Advanced Array Slicing

## Objective

Master advanced slicing techniques including negative steps, conditional slicing, and complex array manipulation patterns.

## Background

Building on Day 1's basic slicing, today focuses on more sophisticated slice operations that are common in real coding challenges. You'll learn negative step patterns, conditional operations, and array rotations.

## Exercises to Implement

### 1. `reverse_slice_with_step(arr, step)`

Extract elements in reverse order with a custom step size.

**Parameters:**

- `arr`: List of integers
- `step`: Integer step size (always positive, but extraction goes in reverse)

**Returns:**

- List of elements extracted in reverse with the given step

**Examples:**

```python
reverse_slice_with_step([1,2,3,4,5,6,7,8,9,10], 1)    # [10,9,8,7,6,5,4,3,2,1]
reverse_slice_with_step([1,2,3,4,5,6,7,8,9,10], 2)    # [10,8,6,4,2]
reverse_slice_with_step([1,2,3,4,5,6,7,8,9,10], 3)    # [10,7,4,1]
reverse_slice_with_step([1,2,3], 1)                    # [3,2,1]
reverse_slice_with_step([], 2)                         # []
```

### 2. `conditional_slice(arr, condition, slice_type)`

Perform different slice operations based on array conditions.

**Parameters:**

- `arr`: List of integers
- `condition`: String - "length_gt_5", "has_duplicates", "all_positive", "all_even"
- `slice_type`: String - "first_half", "last_half", "middle_section", "edges_only"

**Returns:**

- Sliced array based on whether condition is met
- If condition is met: return the specified slice_type
- If condition is not met: return original array

**Examples:**

```python
# Length > 5 condition
conditional_slice([1,2,3,4,5,6,7], "length_gt_5", "first_half")     # [1,2,3] (condition met)
conditional_slice([1,2,3], "length_gt_5", "first_half")              # [1,2,3] (condition not met)

# Has duplicates condition
conditional_slice([1,2,2,3,4], "has_duplicates", "middle_section")   # [2,3] (condition met)
conditional_slice([1,2,3,4,5], "has_duplicates", "middle_section")   # [1,2,3,4,5] (condition not met)

# All positive condition
conditional_slice([1,2,3,4], "all_positive", "edges_only")           # [1,4] (condition met)
conditional_slice([1,-2,3,4], "all_positive", "edges_only")          # [1,-2,3,4] (condition not met)
```

**Slice Types:**

- `"first_half"`: First half of array
- `"last_half"`: Second half of array
- `"middle_section"`: Middle 50% of array (skip first and last 25%)
- `"edges_only"`: Just first and last elements

### 3. `rotate_array(arr, positions, direction)`

Rotate array elements by specified positions in given direction using slicing.

**Parameters:**

- `arr`: List of integers
- `positions`: Integer number of positions to rotate (handle cases > len(arr))
- `direction`: String - "left" or "right"

**Returns:**

- New array with elements rotated

**Examples:**

```python
rotate_array([1,2,3,4,5], 2, "left")     # [3,4,5,1,2]
rotate_array([1,2,3,4,5], 2, "right")    # [4,5,1,2,3]
rotate_array([1,2,3,4,5], 7, "left")     # [3,4,5,1,2] (7 % 5 = 2)
rotate_array([1,2,3,4,5], 0, "left")     # [1,2,3,4,5]
rotate_array([1], 5, "right")            # [1]
rotate_array([], 3, "left")              # []
```

### 4. `extract_pattern(arr, pattern)`

Extract elements following specific patterns using advanced slicing.

**Parameters:**

- `arr`: List of integers
- `pattern`: String describing extraction pattern

**Pattern Types:**

- `"every_nth_from_start"`: Every nth element starting from index 0 (n=3 means indices 0,3,6,9...)
- `"every_nth_from_end"`: Every nth element starting from the end
- `"skip_edges_take_middle"`: Remove first and last element, return middle
- `"alternating_chunks"`: Take elements 0-1, skip 2-3, take 4-5, etc.
- `"pyramid_slice"`: Take 1 element from start, 2 from end, 3 from start, etc.

**Returns:**

- List following the specified pattern

**Examples:**

```python
extract_pattern([1,2,3,4,5,6,7,8,9], "every_nth_from_start")     # [1,4,7] (every 3rd)
extract_pattern([1,2,3,4,5,6,7,8,9], "skip_edges_take_middle")   # [2,3,4,5,6,7,8]
extract_pattern([1,2,3,4,5,6,7,8], "alternating_chunks")         # [1,2,5,6] (take 0-1, skip 2-3, take 4-5, skip 6-7)
```

### 5. `slice_and_dice(arr, operations)`

Apply a sequence of slice operations to an array.

**Parameters:**

- `arr`: List of integers
- `operations`: List of tuples, each containing (operation_type, \*parameters)

**Operation Types:**

- `("reverse",)`: Reverse the current array
- `("take_every", n)`: Take every nth element
- `("remove_edges", n)`: Remove first and last n elements
- `("keep_middle", percentage)`: Keep middle percentage of elements (e.g., 50 means middle 50%)

**Returns:**

- Final array after applying all operations in sequence

**Examples:**

```python
slice_and_dice([1,2,3,4,5,6,7,8,9,10], [
    ("remove_edges", 1),    # [2,3,4,5,6,7,8,9]
    ("take_every", 2),      # [2,4,6,8]
    ("reverse",)            # [8,6,4,2]
])  # Result: [8,6,4,2]

slice_and_dice([1,2,3,4,5,6,7,8], [
    ("keep_middle", 50),    # [3,4,5,6]
    ("reverse",)            # [6,5,4,3]
])  # Result: [6,5,4,3]
```

## Success Criteria

- Master negative step slicing patterns (`arr[::-n]`)
- Understand conditional logic combined with slicing
- Handle edge cases (empty arrays, rotations larger than array length)
- Apply multiple slice operations in sequence
- Use modular arithmetic for rotations

## Practice Tips

1. **Negative Steps**: `arr[::-2]` takes every 2nd element in reverse
2. **Rotation Logic**: `arr[n:] + arr[:n]` for left rotation by n
3. **Conditional Patterns**: Use `if condition: slice1 else slice2`
4. **Edge Cases**: Always check for empty arrays and boundary conditions
5. **Modular Arithmetic**: `positions % len(arr)` to handle large rotations

## Time Goals

- **First attempt**: 20-25 minutes
- **Target speed**: 8-10 minutes
- **Mastery speed**: 3-5 minutes
