# Day 6: Loop Decision Making

## Objective

Develop instantaneous decision-making skills for choosing the optimal loop pattern. Practice rapid pattern recognition through scenario-based exercises that simulate real coding interview conditions.

## Background

This is a decision-making drill day. You'll be given scenarios and must instantly choose the right loop pattern. The goal is to eliminate thinking time - the choice should be automatic based on the requirements. This skill is crucial for coding interviews where time pressure is high.

## Exercises to Implement

### 1. `loop_decision_drill(scenario)`

Given a scenario description, return the optimal loop pattern to use.

**Parameters:**

- `scenario`: String describing what needs to be done

**Returns:**

- String indicating the best loop pattern: "for_val", "for_enumerate", "for_range", or "for_range_specific"

**Scenario Types and Expected Answers:**

```python
loop_decision_drill("sum all values")                    # "for_val"
loop_decision_drill("find index of maximum")             # "for_enumerate"
loop_decision_drill("double all values in place")        # "for_range"
loop_decision_drill("compare each with next")            # "for_range_specific"
loop_decision_drill("count positive numbers")            # "for_val"
loop_decision_drill("print index and value pairs")       # "for_enumerate"
loop_decision_drill("reverse array in place")            # "for_range"
loop_decision_drill("process first 5 elements")          # "for_range_specific"
```

**Decision Logic:**

- `"for_val"`: Only need values, no indices needed
- `"for_enumerate"`: Need both index and value
- `"for_range"`: Need index for modification or only indices
- `"for_range_specific"`: Need specific index ranges or adjacent access

### 2. `implement_scenario(arr, scenario)`

Actually implement the operation described by the scenario using the correct loop pattern.

**Parameters:**

- `arr`: List of integers
- `scenario`: String describing the operation

**Returns:**

- Result depends on scenario (value, index, modified array, etc.)

**Scenarios to Handle:**

```python
implement_scenario([1,2,3,4,5], "sum all values")           # 15
implement_scenario([3,1,4,1,5], "find index of maximum")    # 4 (index of 5)
implement_scenario([1,2,3], "count even numbers")           # 1 (element 2)
implement_scenario([1,2,3,4], "find first negative")        # None
implement_scenario([5,3,8,1], "get maximum value")          # 8
```

### 3. `speed_pattern_recognition(scenarios)`

Given a list of scenarios, return the optimal loop pattern for each one as quickly as possible.

**Parameters:**

- `scenarios`: List of scenario strings

**Returns:**

- List of loop pattern strings in the same order

**Example:**

```python
scenarios = [
    "multiply all by 2 in place",
    "check if any negative",
    "get positions of zeros",
    "calculate average"
]
speed_pattern_recognition(scenarios)
# ["for_range", "for_val", "for_enumerate", "for_val"]
```

### 4. `loop_complexity_analyzer(operation_description)`

Analyze operation complexity and choose the most efficient loop approach.

**Parameters:**

- `operation_description`: String describing a complex operation

**Returns:**

- Dictionary with keys: "pattern", "reasoning", "time_complexity"

**Example:**

```python
loop_complexity_analyzer("find two adjacent elements with maximum sum")
# {
#   "pattern": "for_range_specific",
#   "reasoning": "Need to access arr[i] and arr[i+1]",
#   "time_complexity": "O(n)"
# }
```

### 5. `optimize_nested_loops(outer_operation, inner_operation)`

Given two operations that might create nested loops, suggest the optimal approach.

**Parameters:**

- `outer_operation`: String describing outer loop operation
- `inner_operation`: String describing inner loop operation

**Returns:**

- Dictionary with optimization suggestions

**Examples:**

```python
optimize_nested_loops("iterate all elements", "compare with all other elements")
# {
#   "outer_pattern": "for_enumerate",
#   "inner_pattern": "for_range_specific",
#   "optimization": "Use enumerate for outer, range for inner starting at i+1",
#   "time_complexity": "O(n²)"
# }
```

### 6. `pattern_performance_test(arr, operations)`

Test different loop patterns on the same logical operation and compare conceptual performance.

**Parameters:**

- `arr`: List of integers
- `operations`: List of operation descriptions

**Returns:**

- Dictionary mapping each operation to its optimal pattern and reason

**Example:**

```python
operations = [
    "find maximum element",
    "find maximum element's index",
    "replace maximum with zero"
]
pattern_performance_test([1,5,3,5,2], operations)
# {
#   "find maximum element": {"pattern": "for_val", "reason": "Only need values"},
#   "find maximum element's index": {"pattern": "for_enumerate", "reason": "Need index of max"},
#   "replace maximum with zero": {"pattern": "for_range", "reason": "Need to modify in place"}
# }
```

## Decision Matrix

### Quick Reference Guide:

| Need         | Values Only     | Indices Only                   | Both                      | Adjacent Elements       | Specific Range               |
| ------------ | --------------- | ------------------------------ | ------------------------- | ----------------------- | ---------------------------- |
| **Pattern**  | `for val`       | `for i in range`               | `for i, val in enumerate` | `for i in range(len-1)` | `for i in range(start, end)` |
| **Use Case** | Sum, Max, Count | Print indices, Modify in-place | Find index of element     | Compare neighbors       | Process subset               |

### Common Scenarios:

**Values Only (`for val in arr:`)**:

- Sum all elements
- Find maximum/minimum value
- Count elements matching condition
- Check if any/all elements satisfy condition
- Calculate average

**Indices Only (`for i in range(len(arr)):`)**:

- Print all indices
- Modify elements in place
- Fill array with calculated values
- Swap elements

**Both Index and Value (`for i, val in enumerate(arr):`)**:

- Find index of specific value
- Position-dependent operations
- Filter by position and value
- Track position while processing

**Adjacent Access (`for i in range(len(arr) - 1):`)**:

- Compare each element with next
- Find pairs that meet condition
- Smooth data or apply running operations
- Detect patterns in sequences

## Success Criteria

- Make loop pattern decisions in under 2 seconds per scenario
- Choose the most efficient pattern for each situation
- Understand the performance implications of each choice
- Handle edge cases and complex scenarios

## Practice Tips

1. **Mental Checklist**: "Do I need index? Do I need value? Do I need both?"
2. **Key Words**: "in place" = need indices, "find index" = need enumerate
3. **Adjacent Operations**: Always need index access for arr[i] and arr[i+1]
4. **Speed**: Practice until the decision is automatic, not calculated
5. **Edge Cases**: Always consider empty arrays and single elements

## Time Goals

- **First attempt**: 10-12 minutes
- **Target speed**: 4-5 minutes
- **Mastery speed**: 1-2 minutes (decisions should be instantaneous)
