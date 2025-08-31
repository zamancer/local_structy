# Day 11: Dictionary Patterns and Initialization

## Objective

Master different dictionary creation patterns, initialization methods, and understand when to use dict() vs {} vs defaultdict vs Counter. Build muscle memory for safe dictionary access patterns.

## Background

Dictionaries are Python's key-value mapping structure, essential for counting, caching, grouping, and lookup operations. Today you'll master the fundamental patterns that form the building blocks for all dictionary-based algorithms.

## Exercises to Implement

### 1. `dict_creation_showcase(data, creation_type)`

Demonstrate different ways to create dictionaries from the same data.

**Parameters:**

- `data`: Input data (varies by creation_type)
- `creation_type`: String indicating how to create dictionary

**Creation Types:**

- `"from_lists"`: Create from two lists (keys and values)
- `"from_tuples"`: Create from list of (key, value) tuples
- `"comprehension"`: Create using dictionary comprehension
- `"literal"`: Create using literal syntax
- `"constructor"`: Create using dict() constructor

**Examples:**

```python
# From two lists
dict_creation_showcase([[1,2,3], ['a','b','c']], "from_lists")
# {1: 'a', 2: 'b', 3: 'c'}

# From tuples
dict_creation_showcase([(1,'a'), (2,'b'), (3,'c')], "from_tuples")
# {1: 'a', 2: 'b', 3: 'c'}

# Comprehension from range
dict_creation_showcase(range(1,4), "comprehension")
# {1: 1, 2: 4, 3: 9} (squares)
```

### 2. `safe_dict_access_patterns(d, key, default_value)`

Practice different safe dictionary access methods.

**Parameters:**

- `d`: Dictionary to access
- `key`: Key to look up
- `default_value`: Default value to return if key not found

**Returns:**

- Dictionary showing results of different access patterns

**Examples:**

```python
d = {"a": 1, "b": 2, "c": 3}
safe_dict_access_patterns(d, "d", 0)
# {
#     "using_get": 0,                    # d.get("d", 0)
#     "using_get_no_default": None,      # d.get("d")
#     "using_setdefault": 0,             # d.setdefault("d", 0) - also adds to dict!
#     "using_try_except": 0,             # try: d["d"] except KeyError: return 0
#     "using_in_check": 0,               # if "d" in d: d["d"] else: 0
#     "dict_after_setdefault": {"a": 1, "b": 2, "c": 3, "d": 0},  # setdefault modifies dict
#     "recommendation": "Use get() for read-only, setdefault() to add if missing"
# }
```

### 3. `defaultdict_vs_regular_dict(data, operation_type)`

Compare defaultdict behavior with regular dictionary for different operations.

**Parameters:**

- `data`: List of data to process
- `operation_type`: String describing what to do with data

**Operation Types:**

- `"counting"`: Count occurrences of each element
- `"grouping"`: Group elements by some criteria
- `"accumulating"`: Accumulate values for each key

**Examples:**

```python
from collections import defaultdict

# Counting example
defaultdict_vs_regular_dict([1,2,2,3,1,3,3], "counting")
# {
#     "regular_dict_approach": {
#         "code": "d = {}; for item in data: d[item] = d.get(item, 0) + 1",
#         "result": {1: 2, 2: 2, 3: 3}
#     },
#     "defaultdict_approach": {
#         "code": "d = defaultdict(int); for item in data: d[item] += 1",
#         "result": {1: 2, 2: 2, 3: 3},
#         "advantage": "No need to check if key exists"
#     }
# }
```

### 4. `counter_applications(data, task)`

Use Counter for specialized counting tasks.

**Parameters:**

- `data`: Data to count (list, string, etc.)
- `task`: String describing the counting task

**Task Types:**

- `"most_common"`: Find most common elements
- `"least_common"`: Find least common elements
- `"frequency_analysis"`: Analyze frequency distribution
- `"counter_arithmetic"`: Perform counter arithmetic operations

**Examples:**

```python
from collections import Counter

counter_applications("hello world", "most_common")
# {
#     "original_data": "hello world",
#     "counter": Counter({'l': 3, 'o': 2, 'h': 1, 'e': 1, ' ': 1, 'w': 1, 'r': 1, 'd': 1}),
#     "most_common_3": [('l', 3), ('o', 2), ('h', 1)],
#     "most_common_char": 'l',
#     "most_common_frequency": 3
# }

counter_applications([1,2,2,3,3,3], "frequency_analysis")
# {
#     "total_elements": 6,
#     "unique_elements": 3,
#     "frequency_distribution": {1: 1, 2: 2, 3: 3},
#     "max_frequency": 3,
#     "min_frequency": 1,
#     "average_frequency": 2.0
# }
```

### 5. `dict_initialization_patterns(pattern_type, size)`

Practice different dictionary initialization patterns.

**Parameters:**

- `pattern_type`: String describing initialization pattern
- `size`: Integer size for generated dictionaries

**Pattern Types:**

- `"zeros"`: Initialize all values to 0
- `"empty_lists"`: Initialize all values to empty lists
- `"sequential"`: Initialize with sequential keys and values
- `"computed"`: Initialize with computed values (squares, etc.)

**Examples:**

```python
dict_initialization_patterns("zeros", 3)
# {"key_0": 0, "key_1": 0, "key_2": 0}

dict_initialization_patterns("empty_lists", 3)
# {"group_0": [], "group_1": [], "group_2": []}

dict_initialization_patterns("computed", 4)
# {1: 1, 2: 4, 3: 9, 4: 16} (squares)
```

### 6. `nested_dict_handling(data, structure_type)`

Practice creating and accessing nested dictionary structures.

**Parameters:**

- `data`: Input data to organize
- `structure_type`: Type of nested structure to create

**Structure Types:**

- `"two_level"`: Create dict of dicts
- `"three_level"`: Create dict of dict of dicts
- `"mixed"`: Create dict with mixed value types (list, dict, primitives)
- `"defaultdict_nested"`: Use defaultdict for automatic nesting

**Examples:**

```python
# Two level nesting - group by first letter, then by length
data = ["apple", "ant", "bear", "bee", "cat"]
nested_dict_handling(data, "two_level")
# {
#     'a': {'5': ['apple'], '3': ['ant']},
#     'b': {'4': ['bear'], '3': ['bee']},
#     'c': {'3': ['cat']}
# }

# Mixed structure
nested_dict_handling([1,2,3,4,5], "mixed")
# {
#     "numbers": [1,2,3,4,5],
#     "stats": {"count": 5, "sum": 15, "avg": 3.0},
#     "categories": {"odd": [1,3,5], "even": [2,4]}
# }
```

### 7. `dict_comprehension_mastery(data, comprehension_type)`

Master advanced dictionary comprehension patterns.

**Parameters:**

- `data`: Input data to transform
- `comprehension_type`: Type of comprehension to perform

**Comprehension Types:**

- `"simple"`: Basic key-value mapping
- `"filtered"`: Comprehension with condition
- `"nested"`: Nested comprehension
- `"complex"`: Complex transformation with multiple operations

**Examples:**

```python
# Simple: square mapping
dict_comprehension_mastery(range(1,6), "simple")
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Filtered: only even numbers
dict_comprehension_mastery(range(1,11), "filtered")
# {2: 4, 4: 16, 6: 36, 8: 64, 10: 100}

# Complex: multiple transformations
dict_comprehension_mastery(["apple", "bear", "cat"], "complex")
# {"apple": {"length": 5, "first": "a", "vowels": 2},
#  "bear": {"length": 4, "first": "b", "vowels": 2},
#  "cat": {"length": 3, "first": "c", "vowels": 1}}
```

### 8. `performance_dict_patterns(operation, data_size)`

Compare performance of different dictionary patterns and operations.

**Parameters:**

- `operation`: String describing the operation to test
- `data_size`: Size of test data

**Operations to Test:**

- `"creation_methods"`: Compare different creation methods
- `"access_patterns"`: Compare get() vs [] vs setdefault()
- `"update_methods"`: Compare different ways to update dictionaries
- `"iteration_patterns"`: Compare keys(), values(), items() iteration

**Examples:**

```python
performance_dict_patterns("access_patterns", 1000)
# {
#     "direct_access": {
#         "method": "d[key]",
#         "time_complexity": "O(1) average",
#         "risk": "KeyError if key missing"
#     },
#     "get_method": {
#         "method": "d.get(key, default)",
#         "time_complexity": "O(1) average",
#         "advantage": "Safe, no exceptions"
#     },
#     "setdefault_method": {
#         "method": "d.setdefault(key, default)",
#         "time_complexity": "O(1) average",
#         "side_effect": "Adds key if missing"
#     },
#     "recommendation": "Use get() for read-only, setdefault() for read-and-maybe-add"
# }
```

## Dictionary Pattern Reference

### Safe Access Patterns:

```python
d = {"a": 1, "b": 2}

# Safe reads
value = d.get("c", 0)           # Returns 0 if "c" not found
value = d.get("c")              # Returns None if "c" not found

# Read and add if missing
value = d.setdefault("c", 0)    # Adds "c": 0 if not present, returns value

# Manual check
if "c" in d:
    value = d["c"]
else:
    value = 0
```

### Initialization Patterns:

```python
# Empty dict
d = {}
d = dict()

# From pairs
d = dict([("a", 1), ("b", 2)])
d = dict(zip(keys, values))

# Comprehension
d = {x: x**2 for x in range(5)}

# defaultdict
from collections import defaultdict
d = defaultdict(int)    # missing keys return 0
d = defaultdict(list)   # missing keys return []
```

## Success Criteria

- Choose optimal dictionary creation method for each scenario
- Use safe access patterns (get, setdefault) automatically
- Understand when defaultdict/Counter provide advantages
- Write complex dictionary comprehensions fluently
- Recognize performance implications of different patterns

## Practice Tips

1. **Safety First**: Prefer get() over [] for reading unknown keys
2. **defaultdict**: Use when you need automatic initialization of missing keys
3. **Counter**: Perfect for counting/frequency problems
4. **Comprehensions**: Great for transformations, but keep them readable
5. **setdefault**: Useful for "get current value or initialize" patterns

## Time Goals

- **First attempt**: 20-25 minutes
- **Target speed**: 10-12 minutes
- **Mastery speed**: 4-6 minutes
