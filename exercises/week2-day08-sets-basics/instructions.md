# Day 8: Set Fundamentals

## Objective

Master the core set operations in Python and understand when sets are the optimal data structure. Build fluency with set creation, basic operations, and the O(1) membership testing advantage.

## Background

Sets are Python's implementation of mathematical sets - collections of unique elements with fast membership testing. They excel at eliminating duplicates, checking membership, and performing set theory operations. Today you'll build the foundation for all set-based problem solving.

## Exercises to Implement

### 1. `remove_duplicates(lst)`

Remove duplicates from a list while maintaining some form of order using sets.

**Parameters:**

- `lst`: List of integers (may contain duplicates)

**Returns:**

- List of unique integers (order not guaranteed to match original)

**Examples:**

```python
remove_duplicates([1,2,2,3,1,4,3])     # [1,2,3,4] (order may vary)
remove_duplicates([5,5,5,5])           # [5]
remove_duplicates([1,2,3])             # [1,2,3]
remove_duplicates([])                  # []
remove_duplicates([7])                 # [7]
```

### 2. `set_creation_methods(data)`

Practice different ways to create sets from various data types.

**Parameters:**

- `data`: Either a list, string, or range object

**Returns:**

- Dictionary with different set creation methods and their results

**Examples:**

```python
set_creation_methods([1,2,3,2,1])
# {
#     "from_list": {1,2,3},
#     "from_comprehension": {1,2,3},
#     "manual_creation": {1,2,3},
#     "using_constructor": {1,2,3}
# }

set_creation_methods("hello")
# {
#     "from_string": {'h','e','l','o'},
#     "from_comprehension": {'h','e','l','o'},
#     "manual_creation": {'h','e','l','o'},
#     "using_constructor": {'h','e','l','o'}
# }
```

### 3. `basic_set_operations_drill(initial_set, element)`

Practice fundamental set operations: add, remove, discard, pop, clear.

**Parameters:**

- `initial_set`: Set of integers
- `element`: Integer to use in operations

**Returns:**

- Dictionary showing the result of each operation

**Examples:**

```python
basic_set_operations_drill({1,2,3}, 4)
# {
#     "original": {1,2,3},
#     "after_add": {1,2,3,4},
#     "after_discard_existing": {1,3,4},  # discard 2
#     "after_discard_missing": {1,3,4},   # discard 5 (no error)
#     "after_pop": {3,4},                 # pop removes arbitrary element
#     "final_length": 2
# }
```

### 4. `membership_testing_comparison(lst, targets)`

Compare set vs list performance for membership testing through multiple lookups.

**Parameters:**

- `lst`: List of integers
- `targets`: List of integers to search for

**Returns:**

- Dictionary with results from both data structures and conceptual performance notes

**Examples:**

```python
membership_testing_comparison([1,2,3,4,5], [3,6,1,8])
# {
#     "list_results": [True, False, True, False],  # 3 in list, 6 not in list, etc.
#     "set_results": [True, False, True, False],   # same results
#     "list_complexity": "O(n) per lookup",
#     "set_complexity": "O(1) per lookup",
#     "recommendation": "Use set for multiple lookups"
# }
```

### 5. `set_size_and_properties(data_sets)`

Analyze various sets to understand their properties: size, emptiness, element types.

**Parameters:**

- `data_sets`: List of different sets to analyze

**Returns:**

- List of dictionaries with analysis of each set

**Examples:**

```python
data_sets = [{1,2,3}, set(), {5}, {1,1,1}]  # Note: {1,1,1} becomes {1}
set_size_and_properties(data_sets)
# [
#     {"set": {1,2,3}, "size": 3, "empty": False, "single_element": False},
#     {"set": set(), "size": 0, "empty": True, "single_element": False},
#     {"set": {5}, "size": 1, "empty": False, "single_element": True},
#     {"set": {1}, "size": 1, "empty": False, "single_element": True}
# ]
```

### 6. `convert_and_compare(original_list)`

Convert list to set and back to list, analyzing what changes.

**Parameters:**

- `original_list`: List of integers (may have duplicates)

**Returns:**

- Dictionary comparing original list, intermediate set, and final list

**Examples:**

```python
convert_and_compare([3,1,4,1,5,9,2,6,5])
# {
#     "original_list": [3,1,4,1,5,9,2,6,5],
#     "as_set": {1,2,3,4,5,6,9},  # duplicates removed, order not preserved
#     "back_to_list": [1,2,3,4,5,6,9],  # order may vary
#     "original_length": 9,
#     "unique_count": 7,
#     "duplicates_removed": 2,
#     "order_preserved": False
# }
```

### 7. `practical_set_applications(scenario)`

Solve real-world problems where sets are the optimal choice.

**Parameters:**

- `scenario`: String describing the problem type

**Scenarios to Handle:**

- `"unique_visitors"`: Given list of user IDs, count unique visitors
- `"seen_before"`: Check if we've encountered specific items before
- `"remove_banned_words"`: Remove banned words from a text (word list)
- `"find_new_items"`: Find items that appeared today but not yesterday

**Returns:**

- Result appropriate for the scenario type

**Examples:**

```python
practical_set_applications("unique_visitors")
# Should work with: [101, 102, 101, 103, 102, 104]
# Return: 4 (unique visitor count)

practical_set_applications("seen_before")
# Should work with: check if items [1,2,3] were seen before in [1,4,5,6]
# Return: [True, False, False]
```

## Set Theory Fundamentals

### When to Use Sets:

- ✅ **Eliminate duplicates** from a collection
- ✅ **Fast membership testing** (O(1) vs O(n) for lists)
- ✅ **Mathematical set operations** (union, intersection, etc.)
- ✅ **Track unique items** you've seen
- ✅ **Check for existence** of elements quickly

### When NOT to Use Sets:

- ❌ **Need to preserve order** (use OrderedSet or other structures)
- ❌ **Need to count occurrences** (use Counter or dict)
- ❌ **Elements must be mutable** (sets only store immutable/hashable objects)
- ❌ **Need indexed access** (sets don't support indexing)

### Set Creation Patterns:

```python
# Empty set
empty_set = set()  # NOT {}, which creates empty dict

# From iterable
from_list = set([1,2,3,2,1])    # {1,2,3}
from_string = set("hello")      # {'h','e','l','o'}

# Set comprehension
squares = {x*x for x in range(5)}  # {0,1,4,9,16}

# Literal syntax
literal = {1,2,3,4}
```

## Success Criteria

- Understand when sets provide O(1) vs O(n) advantages
- Master all basic set operations without referring to documentation
- Recognize scenarios where sets are the optimal data structure
- Handle set creation from various data types
- Understand that sets only store unique, immutable elements

## Practice Tips

1. **Empty Set**: Always use `set()`, never `{}` (that's an empty dict)
2. **Membership Testing**: For multiple lookups, convert list to set first
3. **Duplicates**: Sets automatically handle duplicate removal
4. **Immutability**: Only hashable objects can be set elements (int, str, tuple - not list)
5. **Order**: Sets don't preserve insertion order (though CPython 3.7+ maintains it)

## Time Goals

- **First attempt**: 18-22 minutes
- **Target speed**: 8-10 minutes
- **Mastery speed**: 3-5 minutes
