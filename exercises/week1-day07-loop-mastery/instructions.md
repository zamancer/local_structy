# Day 7: Loop Mastery Speed Challenge

## Objective

Achieve complete fluency with all loop patterns through high-speed implementation challenges. This is your final assessment for Week 1 - you should be able to write any loop pattern instantly without thinking.

## Background

This is a speed and accuracy challenge designed to test your mastery of all loop patterns learned this week. You'll implement multiple functions rapidly, combining loop patterns with slicing, searching, and conditional logic. The goal is flawless execution under time pressure.

## Exercises to Implement

### 1. `speed_drill_loops(tasks)`

Implement 10 different mini-functions based on task descriptions, choosing the optimal loop pattern for each.

**Parameters:**

- `tasks`: List of dictionaries, each containing `{"operation": "description", "data": [array]}`

**Returns:**

- List of results in the same order as tasks

**Example Tasks:**

```python
tasks = [
    {"operation": "sum_all", "data": [1,2,3,4,5]},
    {"operation": "find_max_index", "data": [3,1,4,1,5]},
    {"operation": "count_negatives", "data": [-1,2,-3,4]},
    {"operation": "double_in_place", "data": [1,2,3]},
    {"operation": "first_even", "data": [1,3,4,7,8]},
]

# Expected results: [15, 4, 2, [2,4,6], 4]
```

**Operations to Support:**

- `"sum_all"`: Sum all elements
- `"find_max_index"`: Index of maximum element
- `"count_negatives"`: Count negative numbers
- `"double_in_place"`: Double each element (modify input array)
- `"first_even"`: First even number found
- `"all_positive"`: True if all numbers are positive
- `"indices_of_zeros"`: List of indices where value is 0
- `"adjacent_pairs"`: List of tuples (arr[i], arr[i+1])
- `"reverse_in_place"`: Reverse the array (modify input)
- `"every_third"`: Every 3rd element starting from index 0

### 2. `compare_adjacent_with_operation(arr, operation)`

Compare each element with its neighbor using the specified operation.

**Parameters:**

- `arr`: List of integers
- `operation`: String - "sum", "diff", "max", "min", "equal"

**Returns:**

- List of results from comparing adjacent elements

**Examples:**

```python
compare_adjacent_with_operation([1,3,2,5], "sum")      # [4,5,7] (1+3, 3+2, 2+5)
compare_adjacent_with_operation([1,3,2,5], "diff")     # [2,1,3] (|1-3|, |3-2|, |2-5|)
compare_adjacent_with_operation([1,3,2,5], "max")      # [3,3,5] (max(1,3), max(3,2), max(2,5))
compare_adjacent_with_operation([1,3,2,5], "equal")    # [False,False,False] (1==3, 3==2, 2==5)
```

### 3. `iterate_backwards_with_step(arr, step, operation)`

Iterate through array backwards with custom step size and apply operation.

**Parameters:**

- `arr`: List of integers
- `step`: Integer step size
- `operation`: String - "collect", "sum", "count_positive", "find_min"

**Returns:**

- Result based on operation applied to backwards iteration

**Examples:**

```python
iterate_backwards_with_step([1,2,3,4,5,6,7,8], 2, "collect")    # [8,6,4,2] (every 2nd from end)
iterate_backwards_with_step([1,2,3,4,5,6,7,8], 3, "sum")        # 15 (8+5+2 = 15)
iterate_backwards_with_step([1,-2,3,-4,5], 1, "count_positive") # 3 (5,3,1 are positive)
```

### 4. `nested_loop_challenge(arr1, arr2, challenge_type)`

Solve problems requiring nested loops with optimal pattern choices.

**Parameters:**

- `arr1`: First list of integers
- `arr2`: Second list of integers
- `challenge_type`: String describing the challenge

**Challenge Types:**

- `"find_pairs_sum_to_target"`: Find pairs from arr1 and arr2 that sum to 10
- `"count_greater_combinations"`: Count how many arr1[i] > arr2[j] combinations exist
- `"closest_pair"`: Find pair (one from each array) with minimum absolute difference
- `"all_pairs_product"`: List of products arr1[i] \* arr2[j] for all combinations

**Examples:**

```python
nested_loop_challenge([1,3,5], [4,6,2], "find_pairs_sum_to_target")  # [(1,9), (3,7), (5,5)] - pairs that sum to 10
nested_loop_challenge([3,1,4], [2,5], "count_greater_combinations")   # 4 (3>2, 4>2, 4>5, 1<2, 1<5)
```

### 5. `pattern_combination_drill(arr, patterns)`

Apply a sequence of different loop patterns to transform the array step by step.

**Parameters:**

- `arr`: List of integers (will be modified)
- `patterns`: List of pattern descriptions to apply in sequence

**Returns:**

- Final transformed array

**Pattern Descriptions:**

- `"double_evens"`: Double all even numbers in place
- `"remove_negatives"`: Remove negative numbers (return new array)
- `"add_indices"`: Add index value to each element
- `"reverse"`: Reverse the array in place
- `"take_every_second"`: Keep every second element

**Example:**

```python
pattern_combination_drill([1,-2,3,4], ["double_evens", "remove_negatives", "add_indices"])
# Step 1: [1,-2,3,8] (double 4 -> 8)
# Step 2: [1,3,8] (remove -2)
# Step 3: [1,4,10] (add indices: 1+0, 3+1, 8+2)
```

### 6. `loop_performance_comparison(arr, target_operation)`

Implement the same logical operation using different loop patterns and return performance analysis.

**Parameters:**

- `arr`: List of integers
- `target_operation`: String describing operation

**Returns:**

- Dictionary with different approaches and their trade-offs

**Example:**

```python
loop_performance_comparison([1,2,3,4,5], "find_element_and_index")
# {
#   "using_enumerate": {"code": "for i, val in enumerate(arr): if val == target: return i", "best_for": "clean_readable"},
#   "using_range": {"code": "for i in range(len(arr)): if arr[i] == target: return i", "best_for": "explicit_indexing"},
#   "using_index_method": {"code": "return arr.index(target)", "best_for": "simplicity"},
#   "recommendation": "enumerate - best balance of clarity and functionality"
# }
```

## Speed Challenges

### Challenge 1: Lightning Round (5 minutes)

Implement these 10 functions as fast as possible:

1. Sum of squares of all elements
2. Index of first negative number
3. Count elements greater than average
4. Replace all zeros with -1 (in place)
5. Get every 2nd element in reverse
6. Check if array is palindrome
7. Find indices where element equals index
8. Maximum difference between adjacent elements
9. Rotate array left by 2 positions
10. Remove duplicates maintaining order

### Challenge 2: Pattern Recognition Sprint (3 minutes)

Choose correct loop pattern for 20 scenarios instantly.

### Challenge 3: Complex Implementation (7 minutes)

Implement a function that finds all subarrays where sum equals target, using optimal nested loops.

## Success Criteria

- Complete all basic loop patterns in under 1 second each
- Choose optimal pattern without hesitation
- Handle edge cases automatically (empty arrays, single elements)
- Write clean, bug-free code under time pressure
- Demonstrate mastery of all Week 1 concepts

## Performance Targets

### Speed Goals:

- **Lightning Round**: 10 functions in 5 minutes (30 seconds each)
- **Pattern Recognition**: 20 scenarios in 3 minutes (9 seconds each)
- **Complex Implementation**: Full nested loop problem in 7 minutes

### Accuracy Goals:

- 100% correct pattern selection
- 95%+ first-attempt success rate
- Zero syntax errors
- All edge cases handled

## Final Mastery Checklist

By the end of Day 7, you should be able to:

- ✅ Choose `for val in arr:` instantly when you only need values
- ✅ Choose `for i, val in enumerate(arr):` instantly when you need both
- ✅ Choose `for i in range(len(arr)):` instantly for modifications or index-only operations
- ✅ Handle adjacent element access with `for i in range(len(arr) - 1):`
- ✅ Combine loops with slicing operations flawlessly
- ✅ Apply conditional logic within any loop pattern
- ✅ Handle all edge cases without thinking
- ✅ Write nested loops with optimal inner/outer pattern choices

## Time Goals

- **First attempt**: 25-30 minutes
- **Target speed**: 10-12 minutes
- **Mastery speed**: 5-7 minutes
