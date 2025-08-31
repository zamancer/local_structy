# Day 12: Dictionary Operations and Manipulation

## Objective

Master essential dictionary operations: keys(), values(), items(), update(), merging, and iteration patterns. Build fluency with dictionary manipulation and transformation techniques.

## Background

Beyond basic access, dictionaries support rich manipulation operations. Today you'll master iteration patterns, dictionary merging, key/value extraction, and transformation operations that are essential for data processing and analysis tasks.

## Exercises to Implement

### 1. `char_frequency_analysis(text)`

Count character frequencies and provide comprehensive analysis.

**Parameters:**

- `text`: String to analyze

**Returns:**

- Dictionary with frequency analysis and statistics

**Examples:**

```python
char_frequency_analysis("hello world")
# {
#     "frequencies": {'h': 1, 'e': 1, 'l': 3, 'o': 2, ' ': 1, 'w': 1, 'r': 1, 'd': 1},
#     "most_frequent": [('l', 3)],
#     "least_frequent": [('h', 1), ('e', 1), (' ', 1), ('w', 1), ('r', 1), ('d', 1)],
#     "unique_chars": 8,
#     "total_chars": 11,
#     "most_common_char": 'l',
#     "most_common_frequency": 3
# }

char_frequency_analysis("aabbcc")
# {
#     "frequencies": {'a': 2, 'b': 2, 'c': 2},
#     "most_frequent": [('a', 2), ('b', 2), ('c', 2)],  # tie
#     "least_frequent": [('a', 2), ('b', 2), ('c', 2)], # all same
#     "unique_chars": 3,
#     "total_chars": 6,
#     "distribution": "uniform"
# }
```

### 2. `group_by_criteria(items, key_function)`

Group items by applying a key function to each item.

**Parameters:**

- `items`: List of items to group
- `key_function`: Function to determine grouping key for each item

**Returns:**

- Dictionary where keys are criteria results and values are grouped items

**Examples:**

```python
# Group numbers by even/odd
group_by_criteria([1,2,3,4,5,6], lambda x: "even" if x % 2 == 0 else "odd")
# {"odd": [1,3,5], "even": [2,4,6]}

# Group words by length
group_by_criteria(["cat", "dog", "bird", "fish"], lambda x: len(x))
# {3: ["cat", "dog"], 4: ["bird", "fish"]}

# Group words by first letter
group_by_criteria(["apple", "ant", "bear", "bee"], lambda x: x[0])
# {"a": ["apple", "ant"], "b": ["bear", "bee"]}
```

### 3. `most_frequent_elements(lst, n)`

Find the n most frequent elements using dictionary counting.

**Parameters:**

- `lst`: List of elements
- `n`: Number of most frequent elements to return

**Returns:**

- List of tuples (element, frequency) sorted by frequency descending

**Examples:**

```python
most_frequent_elements([1,2,2,3,3,3,4,4,4,4], 3)
# [(4, 4), (3, 3), (2, 2)]

most_frequent_elements("programming", 3)
# [('g', 2), ('r', 2), ('m', 2)]  # ties may vary in order

most_frequent_elements([1,1,2,2,3,3], 5)  # more than available
# [(1, 2), (2, 2), (3, 2)]  # returns all available
```

### 4. `dict_operations_showcase(dict1, dict2)`

Demonstrate various dictionary operations and merging techniques.

**Parameters:**

- `dict1`: First dictionary
- `dict2`: Second dictionary

**Returns:**

- Dictionary showing results of various operations

**Examples:**

```python
dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"c": 30, "d": 4, "e": 5}

dict_operations_showcase(dict1, dict2)
# {
#     "dict1_keys": ["a", "b", "c"],
#     "dict2_keys": ["c", "d", "e"],
#     "all_keys": ["a", "b", "c", "d", "e"],           # union of keys
#     "common_keys": ["c"],                             # intersection of keys
#     "keys_only_in_dict1": ["a", "b"],               # dict1 keys - dict2 keys
#     "keys_only_in_dict2": ["d", "e"],               # dict2 keys - dict1 keys
#     "merged_dict1_priority": {"a": 1, "b": 2, "c": 3, "d": 4, "e": 5},   # dict1 wins conflicts
#     "merged_dict2_priority": {"a": 1, "b": 2, "c": 30, "d": 4, "e": 5},  # dict2 wins conflicts
#     "values_sum_on_common": {"c": 33}                # sum values for common keys
# }
```

### 5. `invert_dictionary(d, handle_duplicates)`

Create inverse mapping from values to keys, handling duplicate values.

**Parameters:**

- `d`: Dictionary to invert
- `handle_duplicates`: String - "first", "last", "list", "error"

**Returns:**

- Inverted dictionary based on duplicate handling strategy

**Examples:**

```python
original = {"a": 1, "b": 2, "c": 1, "d": 3}

invert_dictionary(original, "first")
# {1: "a", 2: "b", 3: "d"}  # first key wins for duplicate values

invert_dictionary(original, "last")
# {1: "c", 2: "b", 3: "d"}  # last key wins for duplicate values

invert_dictionary(original, "list")
# {1: ["a", "c"], 2: ["b"], 3: ["d"]}  # collect all keys for each value

# invert_dictionary(original, "error") would raise exception for duplicates
```

### 6. `merge_dictionaries_advanced(dicts, merge_strategy)`

Merge multiple dictionaries with different conflict resolution strategies.

**Parameters:**

- `dicts`: List of dictionaries to merge
- `merge_strategy`: String describing how to handle key conflicts

**Merge Strategies:**

- `"last_wins"`: Later dictionaries override earlier ones
- `"first_wins"`: Earlier dictionaries take priority
- `"sum_values"`: Sum numeric values for common keys
- `"collect_values"`: Collect all values in lists

**Examples:**

```python
dicts = [{"a": 1, "b": 2}, {"b": 20, "c": 3}, {"c": 30, "d": 4}]

merge_dictionaries_advanced(dicts, "last_wins")
# {"a": 1, "b": 20, "c": 30, "d": 4}

merge_dictionaries_advanced(dicts, "sum_values")
# {"a": 1, "b": 22, "c": 33, "d": 4}  # 2+20=22, 3+30=33

merge_dictionaries_advanced(dicts, "collect_values")
# {"a": [1], "b": [2, 20], "c": [3, 30], "d": [4]}
```

### 7. `dict_filtering_operations(d, filter_type, criteria)`

Filter dictionaries by keys, values, or key-value pairs.

**Parameters:**

- `d`: Dictionary to filter
- `filter_type`: String - "by_keys", "by_values", "by_items", "by_key_length"
- `criteria`: Function or condition for filtering

**Returns:**

- Filtered dictionary

**Examples:**

```python
data = {"apple": 5, "banana": 12, "cherry": 3, "date": 8}

# Filter by values > 5
dict_filtering_operations(data, "by_values", lambda v: v > 5)
# {"banana": 12, "date": 8}

# Filter by key length = 5
dict_filtering_operations(data, "by_key_length", lambda k: len(k) == 5)
# {"apple": 5}

# Filter by key-value relationship (value > len(key))
dict_filtering_operations(data, "by_items", lambda k, v: v > len(k))
# {"banana": 12, "date": 8}  # 12 > 6, 8 > 4
```

### 8. `dict_transformation_pipeline(d, transformations)`

Apply a pipeline of transformations to a dictionary.

**Parameters:**

- `d`: Original dictionary
- `transformations`: List of transformation descriptions

**Transformation Types:**

- `"uppercase_keys"`: Convert all keys to uppercase
- `"square_values"`: Square all numeric values
- `"filter_even_values"`: Keep only items with even values
- `"add_key_length"`: Add key length to each value
- `"reverse_string_values"`: Reverse any string values

**Returns:**

- Dictionary after applying all transformations in sequence

**Examples:**

```python
original = {"a": 2, "bb": 3, "ccc": 4}
transformations = ["uppercase_keys", "square_values", "filter_even_values"]

dict_transformation_pipeline(original, transformations)
# Step 1: {"A": 2, "BB": 3, "CCC": 4}         # uppercase keys
# Step 2: {"A": 4, "BB": 9, "CCC": 16}        # square values
# Step 3: {"A": 4, "CCC": 16}                 # filter even values (4, 16)
```

## Dictionary Operations Reference

### Iteration Patterns:

```python
d = {"a": 1, "b": 2, "c": 3}

# Iterate keys (default)
for key in d:
    print(key, d[key])

# Explicit iteration types
for key in d.keys():        # keys only
for value in d.values():    # values only
for key, value in d.items(): # key-value pairs
```

### Merging Techniques:

```python
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 20, "c": 3}

# Update in place
dict1.update(dict2)  # dict1 modified

# Merge with operator (Python 3.9+)
merged = dict1 | dict2

# Merge with comprehension
merged = {**dict1, **dict2}

# Merge with dict() constructor
merged = dict(dict1, **dict2)
```

### Value Operations:

```python
# Get all keys/values as lists
keys_list = list(d.keys())
values_list = list(d.values())

# Find key with max/min value
max_key = max(d, key=d.get)
min_key = min(d, key=d.get)

# Sort by values
sorted_items = sorted(d.items(), key=lambda x: x[1])
```

## Success Criteria

- Master all dictionary iteration patterns (keys, values, items)
- Perform complex dictionary merging with conflict resolution
- Filter and transform dictionaries fluently
- Implement frequency analysis and grouping operations
- Handle dictionary inversion with duplicate value strategies

## Practice Tips

1. **Iteration**: Use items() when you need both key and value
2. **Merging**: Understand which dictionary takes priority in conflicts
3. **Filtering**: Dictionary comprehensions are clean for filtering
4. **Frequency**: Counter is often better than manual dict counting
5. **Performance**: items() is generally more efficient than separate key/value lookups

## Time Goals

- **First attempt**: 22-28 minutes
- **Target speed**: 12-15 minutes
- **Mastery speed**: 5-8 minutes
