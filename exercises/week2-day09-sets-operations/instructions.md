# Day 9: Set Operations

## Objective

Master mathematical set operations (union, intersection, difference, symmetric difference) and understand how they solve common programming problems efficiently.

## Background

Set operations are the mathematical backbone of many algorithms. Union finds all unique elements, intersection finds common elements, difference finds unique to one set, and symmetric difference finds elements unique to either set. These operations are fundamental to data analysis, filtering, and comparison tasks.

## Exercises to Implement

### 1. `common_elements(list1, list2)`

Find elements that appear in both lists using set intersection.

**Parameters:**

- `list1`: First list of integers
- `list2`: Second list of integers

**Returns:**

- List of elements that appear in both lists (no duplicates)

**Examples:**

```python
common_elements([1,2,3,4], [3,4,5,6])           # [3,4] (order may vary)
common_elements([1,2,2,3], [2,3,3,4])           # [2,3] (duplicates removed)
common_elements([1,2,3], [4,5,6])               # []
common_elements([], [1,2,3])                    # []
common_elements([1,2,3], [1,2,3])               # [1,2,3]
```

### 2. `all_unique_elements(list1, list2)`

Find all unique elements from both lists combined using set union.

**Parameters:**

- `list1`: First list of integers
- `list2`: Second list of integers

**Returns:**

- List of all unique elements from both lists combined

**Examples:**

```python
all_unique_elements([1,2,3], [3,4,5])           # [1,2,3,4,5] (order may vary)
all_unique_elements([1,1,2], [2,2,3])           # [1,2,3]
all_unique_elements([1,2,3], [])                # [1,2,3]
all_unique_elements([], [])                     # []
all_unique_elements([5,4,3], [3,2,1])           # [1,2,3,4,5]
```

### 3. `elements_only_in_first(list1, list2)`

Find elements that exist in first list but not in second list using set difference.

**Parameters:**

- `list1`: First list of integers
- `list2`: Second list of integers

**Returns:**

- List of elements that are in list1 but not in list2

**Examples:**

```python
elements_only_in_first([1,2,3,4], [3,4,5,6])    # [1,2] (order may vary)
elements_only_in_first([1,2,3], [1,2,3])        # []
elements_only_in_first([1,2,3], [])             # [1,2,3]
elements_only_in_first([], [1,2,3])             # []
elements_only_in_first([1,1,2,3], [2])          # [1,3] (duplicates removed)
```

### 4. `elements_in_either_but_not_both(list1, list2)`

Find elements that exist in either list but not in both using symmetric difference.

**Parameters:**

- `list1`: First list of integers
- `list2`: Second list of integers

**Returns:**

- List of elements that are in either list but not in their intersection

**Examples:**

```python
elements_in_either_but_not_both([1,2,3], [3,4,5])  # [1,2,4,5] (order may vary)
elements_in_either_but_not_both([1,2,3], [1,2,3])  # []
elements_in_either_but_not_both([1,2], [3,4])      # [1,2,3,4]
elements_in_either_but_not_both([1,2,3], [])       # [1,2,3]
elements_in_either_but_not_both([], [1,2,3])       # [1,2,3]
```

### 5. `set_operations_analysis(set1, set2)`

Perform all four set operations and return comprehensive analysis.

**Parameters:**

- `set1`: First set of integers
- `set2`: Second set of integers

**Returns:**

- Dictionary with all set operations and their relationships

**Examples:**

```python
set_operations_analysis({1,2,3,4}, {3,4,5,6})
# {
#     "set1": {1,2,3,4},
#     "set2": {3,4,5,6},
#     "union": {1,2,3,4,5,6},
#     "intersection": {3,4},
#     "difference_1_minus_2": {1,2},
#     "difference_2_minus_1": {5,6},
#     "symmetric_difference": {1,2,5,6},
#     "are_disjoint": False,  # have common elements
#     "is_subset": False,     # neither is subset of other
#     "size_comparison": {
#         "set1_size": 4,
#         "set2_size": 4,
#         "union_size": 6,
#         "intersection_size": 2
#     }
# }
```

### 6. `multi_list_operations(lists, operation)`

Perform set operations across multiple lists.

**Parameters:**

- `lists`: List of lists (each containing integers)
- `operation`: String - "union", "intersection", "unique_to_each"

**Returns:**

- Result based on operation type

**Examples:**

```python
lists = [[1,2,3], [2,3,4], [3,4,5]]

multi_list_operations(lists, "union")          # [1,2,3,4,5] (all unique elements)
multi_list_operations(lists, "intersection")   # [3] (common to all lists)
multi_list_operations(lists, "unique_to_each") # [[1], [2], [4,5]] (unique to each list)
```

### 7. `practical_set_problems(problem_type, data)`

Solve real-world problems using set operations.

**Parameters:**

- `problem_type`: String describing the problem
- `data`: Problem-specific data structure

**Problem Types:**

- `"friends_in_common"`: Find mutual friends between users
- `"missing_ingredients"`: Find ingredients you don't have for a recipe
- `"skills_gap_analysis"`: Find skills needed that you don't have
- `"overlapping_schedules"`: Find common free time slots

**Examples:**

```python
# Friends in common
data = {"user1_friends": [101, 102, 103, 104], "user2_friends": [103, 104, 105, 106]}
practical_set_problems("friends_in_common", data)  # [103, 104]

# Missing ingredients
data = {"recipe_needs": ["flour", "eggs", "milk"], "pantry_has": ["flour", "sugar"]}
practical_set_problems("missing_ingredients", data)  # ["eggs", "milk"]
```

### 8. `set_relationship_checker(set1, set2)`

Analyze the mathematical relationship between two sets.

**Parameters:**

- `set1`: First set
- `set2`: Second set

**Returns:**

- Dictionary describing all possible relationships

**Examples:**

```python
set_relationship_checker({1,2}, {1,2,3,4})
# {
#     "set1_subset_of_set2": True,
#     "set2_subset_of_set1": False,
#     "sets_equal": False,
#     "sets_disjoint": False,    # no common elements
#     "overlap_exists": True,
#     "set1_proper_subset": True,  # subset but not equal
#     "set2_proper_subset": False
# }

set_relationship_checker({1,2}, {3,4})
# {
#     "set1_subset_of_set2": False,
#     "set2_subset_of_set1": False,
#     "sets_equal": False,
#     "sets_disjoint": True,     # no common elements
#     "overlap_exists": False,
#     "set1_proper_subset": False,
#     "set2_proper_subset": False
# }
```

## Set Operations Reference

### Mathematical Operations:

```python
set1 = {1,2,3,4}
set2 = {3,4,5,6}

# Union (all elements)
union = set1 | set2          # {1,2,3,4,5,6}
union = set1.union(set2)     # same result

# Intersection (common elements)
intersection = set1 & set2           # {3,4}
intersection = set1.intersection(set2)  # same result

# Difference (in first, not in second)
difference = set1 - set2         # {1,2}
difference = set1.difference(set2)  # same result

# Symmetric difference (in either, but not both)
sym_diff = set1 ^ set2                      # {1,2,5,6}
sym_diff = set1.symmetric_difference(set2)  # same result
```

### Relationship Testing:

```python
# Subset testing
{1,2}.issubset({1,2,3,4})     # True
{1,2,3,4}.issuperset({1,2})   # True

# Disjoint testing
{1,2}.isdisjoint({3,4})       # True (no common elements)
{1,2}.isdisjoint({2,3})       # False (2 is common)
```

## Success Criteria

- Master all four basic set operations (|, &, -, ^)
- Understand when each operation is useful for solving problems
- Use both operator and method syntax fluently
- Apply set operations to solve real-world filtering problems
- Analyze relationships between multiple sets

## Practice Tips

1. **Operator vs Method**: Both `set1 | set2` and `set1.union(set2)` work
2. **Multiple Sets**: Methods can take multiple arguments: `set1.union(set2, set3)`
3. **Empty Sets**: Union with empty set returns original, intersection returns empty
4. **Order Independence**: Set operations don't depend on order of elements
5. **Real Applications**: Think about filtering, matching, and comparison problems

## Time Goals

- **First attempt**: 20-25 minutes
- **Target speed**: 10-12 minutes
- **Mastery speed**: 4-6 minutes
