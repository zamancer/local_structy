# Day 1: Basic Array Slicing

## Objective

Master basic slicing operations on Python arrays to build muscle memory for list manipulation.

## Background

Array slicing is one of the most fundamental operations in Python. The syntax `arr[start:end:step]` allows you to extract portions of arrays efficiently. Today you'll practice the most common slicing patterns that appear in coding interviews.

## Exercises to Implement

### 1. `extract_elements(arr, operation)`

Given an array and an operation string, return the specified slice.

**Parameters:**

- `arr`: List of integers
- `operation`: String specifying which slice to perform

**Operations to support:**

- `"first_3"` → First 3 elements
- `"last_3"` → Last 3 elements
- `"middle"` → Elements from index 2 to 6 (inclusive of 2, exclusive of 7)
- `"every_second"` → Every second element starting from index 0
- `"reverse"` → Entire array in reverse order

**Examples:**

```python
extract_elements([1,2,3,4,5,6,7,8,9,10], "first_3")     # [1,2,3]
extract_elements([1,2,3,4,5,6,7,8,9,10], "last_3")      # [8,9,10]
extract_elements([1,2,3,4,5,6,7,8,9,10], "middle")      # [3,4,5,6]
extract_elements([1,2,3,4,5,6,7,8,9,10], "every_second") # [1,3,5,7,9]
extract_elements([1,2,3,4,5,6,7,8,9,10], "reverse")     # [10,9,8,7,6,5,4,3,2,1]
```

### 2. `slice_practice(arr)`

Apply all the slicing operations from exercise 1 to a single array and return a dictionary with the results.

**Parameters:**

- `arr`: List of integers

**Returns:**

- Dictionary with keys matching the operation names and values being the sliced results

**Example:**

```python
slice_practice([1,2,3,4,5,6,7,8,9,10])
# Returns:
# {
#     "first_3": [1,2,3],
#     "last_3": [8,9,10],
#     "middle": [3,4,5,6],
#     "every_second": [1,3,5,7,9],
#     "reverse": [10,9,8,7,6,5,4,3,2,1]
# }
```

### 3. `array_split_halves(arr)`

Split an array into two halves using slicing. Handle both even and odd length arrays.

**Parameters:**

- `arr`: List of integers

**Returns:**

- Tuple of two lists: (first_half, second_half)
- For odd length arrays, the first half should be smaller

**Examples:**

```python
array_split_halves([1,2,3,4,5,6])        # ([1,2,3], [4,5,6])
array_split_halves([1,2,3,4,5])          # ([1,2], [3,4,5])
array_split_halves([1])                  # ([], [1])
array_split_halves([])                   # ([], [])
```

### 4. `safe_slice(arr, start, end, step)`

Create a slice with the given parameters, but handle edge cases gracefully (no crashes).

**Parameters:**

- `arr`: List of integers
- `start`: Starting index (can be None, negative, or out of bounds)
- `end`: Ending index (can be None, negative, or out of bounds)
- `step`: Step size (can be None, negative, or zero)

**Returns:**

- The sliced array, or empty array if parameters are invalid

**Examples:**

```python
safe_slice([1,2,3,4,5], 1, 4, 1)        # [2,3,4]
safe_slice([1,2,3,4,5], 10, 20, 1)      # []
safe_slice([1,2,3,4,5], -2, None, 1)    # [4,5]
safe_slice([1,2,3,4,5], None, None, -1) # [5,4,3,2,1]
safe_slice([1,2,3,4,5], 1, 4, 0)        # [] (step of 0 is invalid)
```

## Success Criteria

- All functions should use Python slicing syntax (`arr[start:end:step]`)
- Handle edge cases without crashing
- Focus on clean, readable slicing operations
- Each function should be implementable in 1-3 lines of core logic

## Practice Tips

1. Remember that `arr[start:end]` is inclusive of start, exclusive of end
2. Negative indices count from the end: `arr[-1]` is the last element
3. Omitting start/end/step uses defaults: `arr[:]` copies the entire array
4. `arr[::-1]` reverses an array
5. `arr[::2]` takes every second element

## Time Goals

- **First attempt**: 15-20 minutes
- **Target speed**: 5-8 minutes
- **Mastery speed**: 2-3 minutes
