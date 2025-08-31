# Day 4: Search with Conditions

## Objective

Master conditional search patterns using lambda functions, custom conditions, and predicate-based filtering. Learn to search arrays based on complex criteria rather than exact values.

## Background

Real-world search often involves conditions more complex than exact matches. Today you'll practice searching with custom predicates, lambda functions, and logical conditions. These patterns are essential for data filtering and conditional processing.

## Exercises to Implement

### 1. `find_first_condition(arr, condition_func)`

Find the first element that satisfies the given condition function.

**Parameters:**

- `arr`: List of integers
- `condition_func`: Function that takes an integer and returns True/False

**Returns:**

- First element that satisfies the condition
- Return None if no element satisfies the condition

**Examples:**

```python
find_first_condition([1,2,3,4,5], lambda x: x > 3)      # 4
find_first_condition([1,2,3,4,5], lambda x: x % 2 == 0) # 2
find_first_condition([1,3,5,7], lambda x: x % 2 == 0)   # None
find_first_condition([], lambda x: x > 0)               # None
find_first_condition([-1,-2,3], lambda x: x > 0)        # 3
```

### 2. `find_last_condition(arr, condition_func)`

Find the last element that satisfies the given condition function.

**Parameters:**

- `arr`: List of integers
- `condition_func`: Function that takes an integer and returns True/False

**Returns:**

- Last element that satisfies the condition
- Return None if no element satisfies the condition

**Examples:**

```python
find_last_condition([1,2,3,4,5], lambda x: x < 4)       # 3
find_last_condition([2,4,6,8], lambda x: x % 2 == 0)    # 8
find_last_condition([1,3,5,7], lambda x: x % 2 == 0)    # None
find_last_condition([10,5,3,8,2], lambda x: x > 5)      # 8
```

### 3. `count_condition(arr, condition_func)`

Count how many elements satisfy the given condition.

**Parameters:**

- `arr`: List of integers
- `condition_func`: Function that takes an integer and returns True/False

**Returns:**

- Integer count of elements satisfying the condition

**Examples:**

```python
count_condition([1,2,3,4,5], lambda x: x % 2 == 0)      # 2 (elements 2,4)
count_condition([1,2,3,4,5], lambda x: x > 10)          # 0
count_condition([1,2,3,4,5], lambda x: x > 0)           # 5
count_condition([], lambda x: x > 0)                    # 0
count_condition([-1,0,1,2], lambda x: x >= 0)           # 3 (elements 0,1,2)
```

### 4. `any_condition(arr, condition_func)`

Check if any element satisfies the given condition.

**Parameters:**

- `arr`: List of integers
- `condition_func`: Function that takes an integer and returns True/False

**Returns:**

- True if at least one element satisfies the condition
- False if no elements satisfy the condition

**Examples:**

```python
any_condition([1,2,3,4,5], lambda x: x > 4)             # True (element 5)
any_condition([1,2,3,4,5], lambda x: x > 10)            # False
any_condition([1,3,5], lambda x: x % 2 == 0)            # False
any_condition([], lambda x: x > 0)                      # False
any_condition([-5,-3,1], lambda x: x > 0)               # True (element 1)
```

### 5. `all_condition(arr, condition_func)`

Check if all elements satisfy the given condition.

**Parameters:**

- `arr`: List of integers
- `condition_func`: Function that takes an integer and returns True/False

**Returns:**

- True if all elements satisfy the condition
- False if any element doesn't satisfy the condition
- True for empty array (vacuously true)

**Examples:**

```python
all_condition([2,4,6,8], lambda x: x % 2 == 0)          # True (all even)
all_condition([1,2,3,4], lambda x: x % 2 == 0)          # False (1,3 are odd)
all_condition([1,2,3,4,5], lambda x: x > 0)             # True (all positive)
all_condition([], lambda x: x > 0)                      # True (empty array)
all_condition([-1,0,1], lambda x: x >= 0)               # False (-1 is negative)
```

### 6. `filter_with_index(arr, condition_func)`

Filter elements where the condition function receives both value and index.

**Parameters:**

- `arr`: List of integers
- `condition_func`: Function that takes (index, value) and returns True/False

**Returns:**

- List of elements where condition_func(index, value) returns True

**Examples:**

```python
# Keep elements where value > index
filter_with_index([0,2,1,4,3], lambda i,v: v > i)       # [2,4] (indices 1,3)

# Keep elements at even indices
filter_with_index([10,20,30,40,50], lambda i,v: i % 2 == 0) # [10,30,50]

# Keep elements where value equals index
filter_with_index([0,2,2,3,5], lambda i,v: v == i)       # [0,3] (indices 0,3)

# Keep elements where both index and value are even
filter_with_index([1,2,3,4,5,6], lambda i,v: i % 2 == 0 and v % 2 == 0) # [4,6]
```

### 7. `partition_by_condition(arr, condition_func)`

Partition array into two lists based on condition: elements that satisfy it and those that don't.

**Parameters:**

- `arr`: List of integers
- `condition_func`: Function that takes an integer and returns True/False

**Returns:**

- Tuple of two lists: (satisfies_condition, does_not_satisfy_condition)
- Maintain original order within each partition

**Examples:**

```python
partition_by_condition([1,2,3,4,5], lambda x: x % 2 == 0)
# ([2,4], [1,3,5])

partition_by_condition([1,2,3,4,5], lambda x: x > 3)
# ([4,5], [1,2,3])

partition_by_condition([1,2,3], lambda x: x > 10)
# ([], [1,2,3])

partition_by_condition([], lambda x: x > 0)
# ([], [])
```

## Success Criteria

- Understand lambda functions and how to use them with search operations
- Handle edge cases with empty arrays and conditions that match nothing
- Use appropriate loop patterns with conditional logic
- Implement early termination where possible (`any_condition`, `find_first_condition`)
- Understand the difference between `any`, `all`, and counting operations

## Practice Tips

1. **Lambda Functions**: Practice writing inline conditions like `lambda x: x > 5`
2. **Early Exit**: For `any_condition`, return True immediately when condition is met
3. **Short Circuit**: For `all_condition`, return False immediately when condition fails
4. **Index Access**: Use `enumerate()` when you need both index and value
5. **Built-ins**: Python has `any()` and `all()` built-ins, but implement manually for practice

## Time Goals

- **First attempt**: 20-25 minutes
- **Target speed**: 8-10 minutes
- **Mastery speed**: 3-5 minutes
