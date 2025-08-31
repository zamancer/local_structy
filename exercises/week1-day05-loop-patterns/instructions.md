# Day 5: Loop Pattern Fundamentals

## Objective

Master the three core loop patterns in Python and understand when to use each one. Build muscle memory for `for val in arr`, `for i, val in enumerate(arr)`, and `for i in range(len(arr))`.

## Background

Choosing the right loop pattern is crucial for clean, efficient code. Today you'll practice the fundamental decision-making process: when do you need values only, when do you need indices, and when do you need both? This forms the foundation for all array processing.

## Exercises to Implement

### 1. `print_values_only(arr)`

Print all values in the array, one per line. Use the most appropriate loop pattern.

**Parameters:**

- `arr`: List of integers

**Returns:**

- None (function prints to console)

**Expected Output Pattern:**

```python
print_values_only([1,2,3])
# Output:
# 1
# 2
# 3
```

**Loop Pattern to Use:** `for val in arr:`

### 2. `print_indices_only(arr)`

Print all indices in the array, one per line.

**Parameters:**

- `arr`: List of integers

**Returns:**

- None (function prints to console)

**Expected Output Pattern:**

```python
print_indices_only([10,20,30])
# Output:
# 0
# 1
# 2
```

**Loop Pattern to Use:** `for i in range(len(arr)):`

### 3. `print_index_and_value(arr)`

Print both index and value for each element in format: "Index {i}: {value}".

**Parameters:**

- `arr`: List of integers

**Returns:**

- None (function prints to console)

**Expected Output Pattern:**

```python
print_index_and_value([5,10,15])
# Output:
# Index 0: 5
# Index 1: 10
# Index 2: 15
```

**Loop Pattern to Use:** `for i, val in enumerate(arr):`

### 4. `double_values_inplace(arr)`

Double each value in the array by modifying it in place.

**Parameters:**

- `arr`: List of integers (modified in place)

**Returns:**

- None (array is modified in place)

**Examples:**

```python
arr = [1,2,3,4]
double_values_inplace(arr)
print(arr)  # [2,4,6,8]
```

**Loop Pattern to Use:** `for i in range(len(arr)):`
**Why:** Need index to modify arr[i] in place

### 5. `sum_all_elements(arr)`

Calculate the sum of all elements in the array.

**Parameters:**

- `arr`: List of integers

**Returns:**

- Integer sum of all elements

**Examples:**

```python
sum_all_elements([1,2,3,4,5])        # 15
sum_all_elements([])                 # 0
sum_all_elements([-1,1,-2,2])        # 0
```

**Loop Pattern to Use:** `for val in arr:`
**Why:** Only need values, not indices

### 6. `find_max_index(arr)`

Find the index of the maximum element in the array.

**Parameters:**

- `arr`: List of integers (non-empty)

**Returns:**

- Index of the maximum element
- If multiple max elements exist, return the first index

**Examples:**

```python
find_max_index([3,1,4,1,5,9])        # 5 (element 9 at index 5)
find_max_index([5,5,5])              # 0 (first occurrence)
find_max_index([1])                  # 0
```

**Loop Pattern to Use:** `for i, val in enumerate(arr):`
**Why:** Need both value (to compare) and index (to track position)

### 7. `compare_adjacent_elements(arr)`

Print each element alongside its next neighbor, if it exists.

**Parameters:**

- `arr`: List of integers

**Returns:**

- None (function prints to console)

**Expected Output Pattern:**

```python
compare_adjacent_elements([1,2,3,4])
# Output:
# 1 -> 2
# 2 -> 3
# 3 -> 4
```

**Loop Pattern to Use:** `for i in range(len(arr) - 1):`
**Why:** Need to access arr[i] and arr[i+1], requires index control

### 8. `count_even_at_even_indices(arr)`

Count how many even numbers appear at even indices.

**Parameters:**

- `arr`: List of integers

**Returns:**

- Integer count of even numbers at even indices

**Examples:**

```python
count_even_at_even_indices([2,3,4,5,6])     # 2 (elements 2 at index 0, 6 at index 4)
count_even_at_even_indices([1,2,3,4,5])     # 0 (no even numbers at even indices)
count_even_at_even_indices([2,1,4,3,8,7])   # 3 (2 at 0, 4 at 2, 8 at 4)
```

**Loop Pattern to Use:** `for i, val in enumerate(arr):`
**Why:** Need both index (to check if even) and value (to check if even)

## Loop Pattern Decision Rules

### Use `for val in arr:` when:

- ✅ You only need the values
- ✅ You don't need to modify the array
- ✅ You don't need to know positions
- Examples: summing, finding max value, checking conditions

### Use `for i in range(len(arr)):` when:

- ✅ You only need indices
- ✅ You need to modify elements in place
- ✅ You need to access multiple positions (arr[i], arr[i+1])
- ✅ You need specific index ranges

### Use `for i, val in enumerate(arr):` when:

- ✅ You need both index AND value
- ✅ Position matters for your logic
- ✅ You're tracking something based on position
- Examples: finding index of max, position-based conditions

## Success Criteria

- Choose the correct loop pattern for each scenario automatically
- Understand the trade-offs between readability and functionality
- Handle edge cases (empty arrays, single elements)
- Write clean, idiomatic Python loops

## Practice Tips

1. **Decision Process**: Ask yourself "Do I need the index?" first
2. **In-place Modification**: Always requires index access via `range(len())`
3. **Adjacent Access**: When you need `arr[i]` and `arr[i+1]`, use indices
4. **Readability**: Prefer `for val in arr:` when you don't need indices
5. **Don't Use Index When Not Needed**: Avoid `for i in range(len(arr)):` if you only need values

## Time Goals

- **First attempt**: 15-20 minutes
- **Target speed**: 6-8 minutes
- **Mastery speed**: 2-3 minutes
